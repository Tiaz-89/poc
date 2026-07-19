from unittest.mock import MagicMock

from app.settlement import SettlementProcessor


def test_process_success():
    gateway = MagicMock()
    gateway.submit.return_value = {"status": "ok"}

    processor = SettlementProcessor(gateway)
    result = processor.process("STL-001", 199.99)

    assert result == {"status": "ok"}
    gateway.submit.assert_called_once_with("STL-001", 199.99)


def test_process_retries_on_failure():
    gateway = MagicMock()
    gateway.submit.side_effect = [ConnectionError, ConnectionError, {"status": "ok"}]

    processor = SettlementProcessor(gateway)
    result = processor.process("STL-002", 50.00)

    assert result == {"status": "ok"}
    assert gateway.submit.call_count == 3
