import React from "react";
import { BrowserRouter, Routes, Route, Link } from "react-router-dom";

// NOTE (web-dashboard #903): react-router-dom@6 requires react>=18, but the
// project still pins react@17.0.2 -> `npm ci` fails with ERESOLVE before
// this file is ever bundled. See repro.md for the fix.

function Home() {
  return <h1>Dashboard Home</h1>;
}

function Settings() {
  return <h1>Settings</h1>;
}

export default function App() {
  return (
    <BrowserRouter>
      <nav>
        <Link to="/">Home</Link> | <Link to="/settings">Settings</Link>
      </nav>
      <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/settings" element={<Settings />} />
      </Routes>
    </BrowserRouter>
  );
}
