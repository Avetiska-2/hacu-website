# HACU — Hide And Catch Us

The HACU website runs on a static web server with plain HTML, CSS and JavaScript.

## Local preview

From the repository directory:

```sh
python3 -m http.server 8000 --directory site
```

Open <http://localhost:8000>. You can also serve `site/` with any static web server.

## Edit the website

- `site/index.html` — content and structure.
- `site/style.css` — layout, responsive styles, animations, and logo treatment.
- `site/script.js` — motion preference, reveal effects, parallax, and video controls.
- `site/assets/` — artwork and 40-second trailer; see [asset terms](ASSETS.md).

All asset paths are relative, so the site works on a GitHub Pages project URL
and at the root of a custom domain. The site serves its fonts, images, video,
styles and script from the same origin.

### Check changes before publishing

Run the following from the repository root. After reviewing a JavaScript or CSS
edit, use the first command to refresh the digest and URL of each changed file.
Commit the updated HTML together with the edited files.

```sh
python3 tools/check_site.py --refresh-integrity
python3 -I tools/check_site.py
node --check site/script.js
```

The workflow runs the last two checks without rewriting files. Add new public
assets to the allowlist in `tools/check_site.py` when you intentionally ship them.
Keep private files outside `site/`. The browser policy lives near the start of
`index.html`. It limits resource loading and disallows inline code. Asset hashes
detect unexpected changes to individual files. Protect repository write access
because an editor with write access can also change the policy and hashes.

## Publish with GitHub Pages

1. In the repository, open **Settings → Pages**.
2. Under **Build and deployment**, choose **GitHub Actions** as the source.
3. Push to `main`, or run **Deploy website** from the **Actions** tab.
4. Open the URL reported by the successful `github-pages` deployment.

Pull requests run checks with read-only repository access. A successful run
on `main` can upload `site/`. A separate job deploys the resulting artifact with
Pages and OIDC permissions. Restrict the `github-pages` environment to `main`
and require the **Verify website** check in the branch rules. Review pinned
action updates before changing their commit IDs.

Official setup: [GitHub Pages documentation](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages).

## Other hosting

Upload the contents of `site/` to any static host. There is no Sites hosting
configuration or platform-specific client code in this repository.

## License

Website code and documentation: [MIT](LICENSE).
Artwork, footage, and HACU branding are excluded; see [ASSETS.md](ASSETS.md).
The game's source code is not part of this repository.
