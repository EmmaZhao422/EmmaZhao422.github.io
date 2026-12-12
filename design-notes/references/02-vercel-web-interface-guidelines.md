# Vercel Web Interface Guidelines

Source: https://github.com/vercel-labs/web-interface-guidelines (README). Licence: MIT (LICENSE in the repository).

A long checklist of interface details. The items applied to this site:

- Use `:focus-visible` for focus rings; keep every flow keyboard-operable; include a skip link.
- Links are `<a>`, actions are `<button>`. The only button is the theme switch.
- Touch targets around 44 px on phones: navigation links and footer links have vertical padding for this.
- `touch-action: manipulation` on links.
- Honour `prefers-reduced-motion`; animate only `transform` and `opacity`; never `transition: all`.
- Let CSS do layout (grid and intrinsic sizing), no script measurement.
- Typographic details: curly quotes; non-breaking spaces between a number and its unit; tabular figures where numbers are compared; `scroll-margin-top` on anchor targets; `translate="no"` on the name.
- Headings in order, one `h1`.
- Preload only the fonts needed above the fold; set `theme-color` and `color-scheme`.
- Hover and focus states have at least as much contrast as the resting state.

Not applied: its preference for Title Case headings (this site uses sentence case throughout), and everything about forms, drag gestures and data mutation, since the site has none.
