import { describe, it, expect } from "vitest";
import { render, screen } from "@testing-library/react";
import App from "./App";

describe("App", () => {
  it("renders the dashboard home heading", () => {
    render(<App />);
    expect(screen.getByText("Dashboard Home")).toBeTruthy();
  });
});
