# HACU — Hide And Catch Us

The standalone, animated website for HACU. Plain HTML, CSS, and JavaScript:
no build step, backend, ChatGPT account, or OpenAI API key is required to run it.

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
and when hosted at the root of a custom domain. The only external page resources
are Google Fonts; fallback fonts work if the font service is unavailable.

## Publish with GitHub Pages

1. In the repository, open **Settings → Pages**.
2. Under **Build and deployment**, choose **GitHub Actions** as the source.
3. Push to `main`, or run **Deploy website** from the **Actions** tab.
4. Open the URL reported by the successful `github-pages` deployment.

The workflow uploads only `site/`. Updates to `main` publish automatically.
No repository secrets are needed. Repository permissions for Pages and Actions
must allow the workflow to run.

Official setup: [GitHub Pages documentation](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages).

## Other hosting

Upload the contents of `site/` to any static host. There is no Sites hosting
configuration or platform-specific client code in this repository.

## License

Website code and documentation: [MIT](LICENSE).
Artwork, footage, and HACU branding are excluded; see [ASSETS.md](ASSETS.md).
The game's source code is not part of this repository.
