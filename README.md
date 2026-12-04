# Inkboard

A free, offline whiteboard for teaching — built for live physics lectures with a pen tablet.

- Pens with pressure, highlighter, eraser that cuts through ink, laser pointer
- Plain, graph-paper, lined or dotted pages on white, cream, chalkboard or black
- Shapes, vectors with Δx / Δy / magnitude / angle readouts, graph axes, snap to grid
- Shape cleanup: draw a rough line, circle, rectangle or triangle and hold the pen still to tidy it
- LaTeX equations, a physics stamp library (mechanics, circuits, optics, fields), ruler, protractor and compass
- Import PDFs (one slide per page) and images; export every slide to one PDF
- Save and reopen boards as `.inkboard` files

**Privacy:** Inkboard is one self-contained page. It loads nothing from the internet and sends nothing anywhere — everything you draw or import stays in your browser. On shared or classroom computers, open **Settings** and turn off **Keep my board in this browser between visits**.

## Using it

- **Online:** open the deployed site.
- **Offline:** download [`public/index.html`](public/index.html) and open it in Firefox or Chromium. Nothing else is needed.

Press <kbd>?</kbd> inside the app for every tool and shortcut.

## What's in this repository

| Path | What it is |
|---|---|
| `public/index.html` | The whole app (this is what gets deployed) |
| `public/_headers` | Security headers Cloudflare Pages adds to every response |
| `public/licenses/` | License texts for Inkboard and the bundled libraries |
| `src/inkboard.html` | The app's source, before the libraries are embedded |
| `build.py`, `scripts/fetch-vendor.sh` | Rebuild `public/index.html` from source (optional) |
| `LICENSE` | GNU GPL v3.0 |
| `THIRD_PARTY_NOTICES.md` | Bundled libraries, versions and licenses |

---

## Step-by-step: publish on GitHub and Cloudflare Pages

You only do Parts 1 and 2 once. Part 3 is how you update the site later.

### Part 1 — Put the project on GitHub

1. Unzip `inkboard-repo.zip`. You get a folder called `inkboard`. Move it wherever you keep projects, for example `~/Projects/inkboard`.
2. Go to <https://github.com/new> and fill in:
   - **Repository name:** `inkboard`
   - **Public**
   - Leave **Add a README**, **.gitignore** and **license** all unchecked (this folder already has them).
   - Click **Create repository**.
3. Open a terminal and run these lines one at a time. Replace `YOUR-USERNAME` with your GitHub username.

   ```bash
   cd ~/Projects/inkboard
   git init -b main
   git add .
   git commit -m "Inkboard: first public release"
   git remote add origin https://github.com/YOUR-USERNAME/inkboard.git
   git push -u origin main
   ```

   If `git push` asks for a password, GitHub needs a **personal access token** rather than your account password (create one at <https://github.com/settings/tokens>), or run `gh auth login` first if you have the GitHub CLI installed.

   *Shortcut with the GitHub CLI:* instead of step 2 and the last two lines above, run `gh repo create inkboard --public --source . --push` after the `git commit` line.

4. Refresh the repository page on GitHub — you should see `public/`, `src/`, `README.md` and the other files.

### Part 2 — Deploy with Cloudflare Pages

1. Sign in at <https://dash.cloudflare.com> and open **Workers & Pages** in the left sidebar.
2. Click **Create application**. Cloudflare may show Workers options first — look near the bottom of the page for the link to continue to **Pages** (**Get started** / **Continue to Pages**), then choose **Import an existing Git repository**.
3. Choose **GitHub** and approve the connection. When GitHub asks which repositories Cloudflare may see, pick **Only select repositories** → `inkboard`.
4. Select the `inkboard` repository and click **Begin setup**.
5. On **Set up builds and deployments**, enter exactly:

   | Field | Value |
   |---|---|
   | Project name | `inkboard` (this becomes the web address) |
   | Production branch | `main` |
   | Framework preset | **None** |
   | Build command | *(leave empty)* |
   | Build output directory | `public` |
   | Root directory (advanced) | *(leave empty)* |
   | Environment variables | *(none)* |

6. Click **Save and Deploy**. It takes about a minute. Then click **Continue to project** to see your address, something like `https://inkboard.pages.dev` (Cloudflare adds a few characters if the name is taken).
7. Open the address and try it: draw, insert an equation, import a PDF.
8. *(Optional)* Check that the security headers are live. In a terminal:

   ```bash
   curl -sI https://inkboard.pages.dev | grep -i content-security-policy
   ```

   You should see a line starting with `content-security-policy: default-src 'none'`.

9. *(Optional)* To use your own domain, open the project's **Custom domains** tab and follow the prompts.

### Part 3 — Updating the site later

When you get a new version of Inkboard:

1. Replace `public/index.html` (and `src/inkboard.html`, if you were given one) in your `inkboard` folder.
2. In the terminal:

   ```bash
   cd ~/Projects/inkboard
   git add .
   git commit -m "Update Inkboard"
   git push
   ```

3. Cloudflare notices the push and redeploys automatically within a minute or two.

---

## Notes

- **Embedding in another website:** `public/_headers` contains `frame-ancestors 'none'`, which stops other sites from showing Inkboard inside a frame. To embed it in your own site, change that part to `frame-ancestors https://www.your-site.com` and push.
- **Rebuilding from source (optional):** needs `npm` and `python3`. Run `./scripts/fetch-vendor.sh` (downloads the exact library versions), then `python3 build.py`. It rewrites `public/index.html`.
- **Your lesson files:** `.gitignore` keeps `.inkboard` and `.pdf` files out of the repository, so you can't publish a lesson by accident.

## License

Inkboard is free software, licensed under the GNU General Public License v3.0 — see [`LICENSE`](LICENSE). Bundled libraries keep their own licenses; see [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).
