# Third-party components

Inkboard bundles the following components, unmodified, inside `public/index.html` so it works offline. Their full license texts are in [`public/licenses/`](public/licenses/), which is also published with the site.

| Component | Version | Used for | License | Copyright |
|---|---|---|---|---|
| [MathJax](https://www.mathjax.org/) (`es5/tex-svg-full.js`) | 3.2.2 | Typesetting LaTeX equations | Apache License 2.0 — [`MathJax-Apache-2.0.txt`](public/licenses/MathJax-Apache-2.0.txt) | The MathJax Consortium |
| [PDF.js](https://mozilla.github.io/pdf.js/) (`pdfjs-dist`, `build/pdf.min.mjs` and `build/pdf.worker.min.mjs`) | 4.10.38 | Importing PDF pages as slides | Apache License 2.0 — [`PDF.js-Apache-2.0.txt`](public/licenses/PDF.js-Apache-2.0.txt) | Mozilla Foundation and PDF.js contributors |
| [Patrick Hand](https://fonts.google.com/specimen/Patrick+Hand) font (latin subset, via `@fontsource/patrick-hand`) | 5.3.0 | The "Hand" text font | SIL Open Font License 1.1 — [`PatrickHand-OFL-1.1.txt`](public/licenses/PatrickHand-OFL-1.1.txt) | © 2010–2012 Patrick Wagesreiter |

Inkboard's own code is licensed under the GNU General Public License v3.0 (see [`LICENSE`](LICENSE)). The Apache-2.0 components are compatible with GPL-3.0, and the font is embedded as a separate font file under its own license.

PDF.js is loaded with `isEvalSupported: false`, and the version used (4.10.38) already contains the fix for CVE-2024-4367.
