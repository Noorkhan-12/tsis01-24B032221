# Design

## Sitemap and wireframes
One-page portfolio with eight required content sections plus a dedicated professional experience section and anchored navigation. See diagrams/sitemap.mmd, wireframe-desktop.svg and wireframe-mobile.svg.

## UML diagrams
Use-case model in diagrams/use-case.puml and component model in diagrams/components.mmd.

## Architecture and page structure
Static HTML shell + CSS + separate JavaScript translation dictionary + presentation controller. No server-side application or external package. InfinityFree only serves static files. The page uses a semantic header, nav, main, sections and footer; eight data-section markers are stable across languages.

## Navigation and language switching
Anchors point to stable section IDs. The footer Privacy link opens a native modal dialog with the same localized notice, keyboard dismissal and focus restoration; the inline privacy section remains the anchor fallback. The hero monogram has no decorative numeric label. Three visible language buttons are available even on small screens. Selecting a language updates labels, cards, title, description, document language and selected-button state without replacing the route. A browser preference is stored locally when available; storage errors must not prevent switching.

## Storage
No personal visitor data, cookies, database or remote requests from the application. Optional localStorage contains only the language code.

## Design decisions and trade-offs
1. Static HTML/CSS/JS instead of a framework: no dependency install or build and straightforward InfinityFree deployment; requires manual discipline for shared components and tests.
2. Single-page anchored navigation instead of separate translated pages: users keep their location during language change; less granular search indexing and no separate page URLs.
3. No login or contact form: smaller attack surface, no visitor data collection; GitHub and a mailto link to the approved public email are professional contact routes instead of an on-site messaging system.

## Reused components
None. Browser APIs, CSS and system fonts only; see LICENSES.md.
