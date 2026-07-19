#!/usr/bin/env python3
"""
run_all_tests.py

Discovers every service folder under `generated/` (each containing an
`app/`, `tests/`, and `requirements.txt`), creates an isolated virtual
environment per service, installs its dependencies, runs its pytest
suite, and produces a consolidated console summary plus JSON and HTML
reports.

Designed to be invoked from a Jenkins pipeline like:

    python run_all_tests.py --root generated --report-dir reports

Exit code is non-zero if any service's tests failed or errored, so
Jenkins can mark the build as failed/unstable based on it, while the
script itself always finishes the full run across all services first.
"""

from __future__ import annotations

import argparse
import dataclasses
import datetime
import html
import json
import os
import subprocess
import sys
import venv
from pathlib import Path
from typing import Optional


@dataclasses.dataclass
class ServiceResult:
    name: str
    path: str
    status: str  # "passed", "failed", "error"
    duration_seconds: float
    venv_setup_ok: bool
    install_ok: bool
    tests_ok: bool
    return_code: Optional[int]
    stdout_tail: str
    stderr_tail: str
    junit_summary: Optional[dict] = None


def discover_services(root: Path) -> list[Path]:
    """Return all immediate subdirectories of root that look like a service
    (i.e. contain a tests/ folder)."""
    services = []
    for entry in sorted(root.iterdir()):
        if entry.is_dir() and (entry / "tests").is_dir():
            services.append(entry)
    return services


def tail(text: str, max_chars: int = 4000) -> str:
    if len(text) <= max_chars:
        return text
    return "...[truncated]...\n" + text[-max_chars:]


def venv_paths(venv_dir: Path) -> tuple[Path, Path]:
    """Return (python_executable, pip_executable) inside a venv,
    handling Windows vs POSIX layout."""
    if os.name == "nt":
        python_exe = venv_dir / "Scripts" / "python.exe"
        pip_exe = venv_dir / "Scripts" / "pip.exe"
    else:
        python_exe = venv_dir / "bin" / "python"
        pip_exe = venv_dir / "bin" / "pip"
    return python_exe, pip_exe


def run_service(service_dir: Path, work_dir: Path, timeout: int) -> ServiceResult:
    name = service_dir.name
    start = datetime.datetime.now()

    venv_dir = work_dir / f"venv-{name}"
    requirements = service_dir / "requirements.txt"

    venv_setup_ok = False
    install_ok = False
    tests_ok = False
    return_code: Optional[int] = None
    stdout_parts: list[str] = []
    stderr_parts: list[str] = []
    junit_summary = None

    # 1. Create a fresh venv for this service
    try:
        venv.EnvBuilder(with_pip=True, clear=True).create(str(venv_dir))
        venv_setup_ok = True
    except Exception as exc:  # noqa: BLE001
        stderr_parts.append(f"venv creation failed: {exc}")
        duration = (datetime.datetime.now() - start).total_seconds()
        return ServiceResult(
            name=name,
            path=str(service_dir),
            status="error",
            duration_seconds=duration,
            venv_setup_ok=False,
            install_ok=False,
            tests_ok=False,
            return_code=None,
            stdout_tail="",
            stderr_tail=tail("\n".join(stderr_parts)),
        )

    python_exe, pip_exe = venv_paths(venv_dir)

    # 2. Install dependencies (requirements.txt + pytest, since the
    #    service's own requirements.txt may not list it)
    try:
        install_cmd = [str(pip_exe), "install", "--quiet", "--upgrade", "pip"]
        proc = subprocess.run(install_cmd, capture_output=True, text=True, timeout=timeout)
        stdout_parts.append(proc.stdout)
        stderr_parts.append(proc.stderr)

        install_cmd = [str(pip_exe), "install", "--quiet", "pytest"]
        if requirements.is_file():
            install_cmd += ["-r", str(requirements)]
        proc = subprocess.run(install_cmd, capture_output=True, text=True, timeout=timeout)
        stdout_parts.append(proc.stdout)
        stderr_parts.append(proc.stderr)
        install_ok = proc.returncode == 0
    except subprocess.TimeoutExpired as exc:
        stderr_parts.append(f"dependency install timed out: {exc}")
        install_ok = False
    except Exception as exc:  # noqa: BLE001
        stderr_parts.append(f"dependency install failed: {exc}")
        install_ok = False

    if not install_ok:
        duration = (datetime.datetime.now() - start).total_seconds()
        return ServiceResult(
            name=name,
            path=str(service_dir),
            status="error",
            duration_seconds=duration,
            venv_setup_ok=venv_setup_ok,
            install_ok=False,
            tests_ok=False,
            return_code=None,
            stdout_tail=tail("\n".join(stdout_parts)),
            stderr_tail=tail("\n".join(stderr_parts)),
        )

    # 3. Run pytest, writing a per-service JUnit XML for detailed records
    junit_path = work_dir / f"junit-{name}.xml"
    try:
        test_cmd = [
            str(python_exe), "-m", "pytest", "tests",
            f"--junitxml={junit_path}",
            "-v",
        ]
        proc = subprocess.run(
            test_cmd, cwd=str(service_dir), capture_output=True, text=True, timeout=timeout
        )
        stdout_parts.append(proc.stdout)
        stderr_parts.append(proc.stderr)
        return_code = proc.returncode
        # pytest: 0 = all passed, 1 = some tests failed, other = error/usage issue
        tests_ok = return_code == 0
    except subprocess.TimeoutExpired as exc:
        stderr_parts.append(f"pytest run timed out: {exc}")
        tests_ok = False
    except Exception as exc:  # noqa: BLE001
        stderr_parts.append(f"pytest run failed: {exc}")
        tests_ok = False

    if junit_path.is_file():
        junit_summary = parse_junit_summary(junit_path)

    if tests_ok:
        status = "passed"
    elif return_code == 1:
        status = "failed"
    else:
        status = "error"

    duration = (datetime.datetime.now() - start).total_seconds()
    return ServiceResult(
        name=name,
        path=str(service_dir),
        status=status,
        duration_seconds=duration,
        venv_setup_ok=venv_setup_ok,
        install_ok=install_ok,
        tests_ok=tests_ok,
        return_code=return_code,
        stdout_tail=tail("\n".join(stdout_parts)),
        stderr_tail=tail("\n".join(stderr_parts)),
        junit_summary=junit_summary,
    )


def parse_junit_summary(junit_path: Path) -> Optional[dict]:
    """Pull basic counts out of the per-service JUnit XML without
    requiring extra dependencies."""
    try:
        import xml.etree.ElementTree as ET

        tree = ET.parse(junit_path)
        root = tree.getroot()
        suite = root if root.tag == "testsuite" else root.find("testsuite")
        if suite is None:
            return None
        return {
            "tests": int(suite.attrib.get("tests", 0)),
            "failures": int(suite.attrib.get("failures", 0)),
            "errors": int(suite.attrib.get("errors", 0)),
            "skipped": int(suite.attrib.get("skipped", 0)),
            "time": float(suite.attrib.get("time", 0.0)),
        }
    except Exception:  # noqa: BLE001
        return None


def write_json_report(results: list[ServiceResult], report_path: Path) -> None:
    payload = {
        "generated_at": datetime.datetime.now().isoformat(),
        "total_services": len(results),
        "passed": sum(1 for r in results if r.status == "passed"),
        "failed": sum(1 for r in results if r.status == "failed"),
        "errors": sum(1 for r in results if r.status == "error"),
        "services": [dataclasses.asdict(r) for r in results],
    }
    report_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")


def write_html_report(results: list[ServiceResult], report_path: Path) -> None:
    passed = sum(1 for r in results if r.status == "passed")
    failed = sum(1 for r in results if r.status == "failed")
    errors = sum(1 for r in results if r.status == "error")
    total = len(results)

    status_colors = {"passed": "#1e7e34", "failed": "#c0392b", "error": "#b9770e"}

    rows = []
    for r in results:
        color = status_colors.get(r.status, "#555")
        junit = r.junit_summary or {}
        details_id = f"details-{r.name}"
        rows.append(f"""
        <tr>
            <td>{html.escape(r.name)}</td>
            <td style="color:{color}; font-weight:600;">{r.status.upper()}</td>
            <td>{junit.get('tests', '-')}</td>
            <td>{junit.get('failures', '-')}</td>
            <td>{junit.get('errors', '-')}</td>
            <td>{junit.get('skipped', '-')}</td>
            <td>{r.duration_seconds:.1f}s</td>
            <td><button onclick="document.getElementById('{details_id}').classList.toggle('hidden')">view</button></td>
        </tr>
        <tr id="{details_id}" class="hidden details-row">
            <td colspan="8">
                <strong>Path:</strong> {html.escape(r.path)}<br/>
                <strong>venv ok:</strong> {r.venv_setup_ok} &nbsp;
                <strong>install ok:</strong> {r.install_ok} &nbsp;
                <strong>return code:</strong> {r.return_code}
                <details><summary>stdout (tail)</summary><pre>{html.escape(r.stdout_tail)}</pre></details>
                <details><summary>stderr (tail)</summary><pre>{html.escape(r.stderr_tail)}</pre></details>
            </td>
        </tr>
        """)

    html_doc = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>Test Run Report</title>
<style>
    body {{ font-family: -apple-system, Segoe UI, Arial, sans-serif; margin: 24px; color: #222; }}
    h1 {{ margin-bottom: 4px; }}
    .summary {{ display: flex; gap: 16px; margin: 16px 0 24px; }}
    .card {{ padding: 12px 20px; border-radius: 8px; background: #f4f4f5; min-width: 110px; text-align: center; }}
    .card .num {{ font-size: 28px; font-weight: 700; }}
    table {{ width: 100%; border-collapse: collapse; }}
    th, td {{ padding: 8px 10px; border-bottom: 1px solid #e2e2e2; text-align: left; font-size: 14px; }}
    th {{ background: #fafafa; }}
    .hidden {{ display: none; }}
    pre {{ background: #1e1e1e; color: #eee; padding: 10px; overflow-x: auto; font-size: 12px; max-height: 300px; }}
    button {{ cursor: pointer; }}
</style>
</head>
<body>
    <h1>Service Test Report</h1>
    <p>Generated: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
    <div class="summary">
        <div class="card"><div class="num">{total}</div>Total</div>
        <div class="card" style="color:#1e7e34;"><div class="num">{passed}</div>Passed</div>
        <div class="card" style="color:#c0392b;"><div class="num">{failed}</div>Failed</div>
        <div class="card" style="color:#b9770e;"><div class="num">{errors}</div>Errors</div>
    </div>
    <table>
        <tr>
            <th>Service</th><th>Status</th><th>Tests</th><th>Failures</th>
            <th>Errors</th><th>Skipped</th><th>Duration</th><th></th>
        </tr>
        {''.join(rows)}
    </table>
</body>
</html>
"""
    report_path.write_text(html_doc, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Run tests for every service under a root folder.")
    parser.add_argument("--root", default="generated", help="Root folder containing service subfolders.")
    parser.add_argument("--report-dir", default="reports", help="Where to write JSON/HTML reports.")
    parser.add_argument("--work-dir", default=".test-work", help="Where to create per-service venvs and JUnit XML.")
    parser.add_argument("--timeout", type=int, default=900, help="Per-step timeout in seconds (install/test).")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    report_dir = Path(args.report_dir).resolve()
    work_dir = Path(args.work_dir).resolve()

    if not root.is_dir():
        print(f"ERROR: root folder not found: {root}", file=sys.stderr)
        return 2

    report_dir.mkdir(parents=True, exist_ok=True)
    work_dir.mkdir(parents=True, exist_ok=True)

    services = discover_services(root)
    if not services:
        print(f"No services with a tests/ folder found under {root}")
        return 2

    print(f"Discovered {len(services)} service(s) under {root}:")
    for s in services:
        print(f"  - {s.name}")
    print()

    results: list[ServiceResult] = []
    for service_dir in services:
        print(f"=== Running: {service_dir.name} ===")
        result = run_service(service_dir, work_dir, args.timeout)
        results.append(result)
        symbol = {"passed": "PASS", "failed": "FAIL", "error": "ERROR"}[result.status]
        print(f"  -> {symbol} ({result.duration_seconds:.1f}s)")
        
        # 🛠️ FIX APPLIED HERE: Print stdout_tail if stderr_tail is empty so actual failures print out!
        if result.status != "passed":
            if result.stdout_tail and result.stdout_tail.strip():
                print(f"     last stdout lines:\n{result.stdout_tail[-2000:]}")
            if result.stderr_tail and result.stderr_tail.strip():
                print(f"     last stderr lines:\n{result.stderr_tail[-1000:]}")
        print()

    # Console summary table
    print("=" * 70)
    print("SUMMARY")
    print("=" * 70)
    print(f"{'Service':35} {'Status':8} {'Tests':6} {'Fail':5} {'Err':5} {'Time':8}")
    for r in results:
        j = r.junit_summary or {}
        print(
            f"{r.name:35} {r.status:8} "
            f"{str(j.get('tests', '-')):6} {str(j.get('failures', '-')):5} "
            f"{str(j.get('errors', '-')):5} {r.duration_seconds:6.1f}s"
        )

    passed = sum(1 for r in results if r.status == "passed")
    failed = sum(1 for r in results if r.status == "failed")
    errored = sum(1 for r in results if r.status == "error")
    print("-" * 70)
    print(f"Total: {len(results)}  Passed: {passed}  Failed: {failed}  Errors: {errored}")
    print("=" * 70)

    json_path = report_dir / "test-report.json"
    html_path = report_dir / "test-report.html"
    write_json_report(results, json_path)
    write_html_report(results, html_path)
    print(f"\nJSON report: {json_path}")
    print(f"HTML report: {html_path}")

    return 0 if (failed == 0 and errored == 0) else 1


if __name__ == "__main__":
    sys.exit(main())