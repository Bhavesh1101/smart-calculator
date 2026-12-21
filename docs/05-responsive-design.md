# Responsive design

Approach: mobile first, one CSS file, no framework.

- Layout: a single column up to 720 px wide; calculator and history side by side above it.
- The keypad is a 4-column CSS grid with `minmax(0, 1fr)` so it never forces a horizontal scroll.
- Buttons are at least 52-58 px tall for touch.
- Long expressions and results use `overflow-wrap: anywhere`; very long results get a smaller font.
- Themes use CSS variables; the saved choice, or the system preference, is applied on load.
- `body` has `overflow-x: hidden` as a safety net.

Manual check (Chrome/Edge DevTools, Ctrl+Shift+M): test 360 px (phone), 768 px (tablet),
1366 px (laptop) and 1920 px (desktop). Confirm: no horizontal scrollbar, all keys
reachable, history readable, both themes legible.

Screenshots: add them to `docs/screenshots/` and link them in the README.
