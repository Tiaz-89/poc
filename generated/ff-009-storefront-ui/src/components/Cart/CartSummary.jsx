import React from "react";
// NOTE (storefront-ui #774): on case-sensitive filesystems (Linux CI) this
// import fails to resolve because the actual file is `FormatCurrency.js`,
// not `formatCurrency.js`/`.jsx`.
//   Module not found: Error: Can't resolve '../../utils/formatCurrency'
// Suggested fix: rename the import (or the file) so the casing matches.
import { formatCurrency } from "../../utils/formatCurrency";

export default function CartSummary({ items }) {
  const total = items.reduce((sum, item) => sum + item.price * item.quantity, 0);

  return (
    <div className="cart-summary">
      <h2>Order Summary</h2>
      <ul>
        {items.map((item) => (
          <li key={item.id}>
            {item.name} x{item.quantity} — {formatCurrency(item.price * item.quantity)}
          </li>
        ))}
      </ul>
      <div className="cart-summary__total">Total: {formatCurrency(total)}</div>
    </div>
  );
}
