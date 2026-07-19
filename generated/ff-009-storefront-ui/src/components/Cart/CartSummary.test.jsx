import { describe, it, expect } from "vitest";
import { render, screen } from "@testing-library/react";
import CartSummary from "./CartSummary";

describe("CartSummary", () => {
  it("renders the order total", () => {
    const items = [
      { id: 1, name: "Widget", price: 9.99, quantity: 2 },
      { id: 2, name: "Gadget", price: 19.99, quantity: 1 },
    ];

    render(<CartSummary items={items} />);

    expect(screen.getByText(/Total:/)).toBeTruthy();
  });
});
