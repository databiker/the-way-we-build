# Reading site

The GitHub Pages site is generated from the canonical book indexes, guide Markdown and existing storybook artwork. Only guides marked **Reviewed** are published, in indexed reading order. Guide URLs use stable IDs, so renumbering source folders does not change a reader's bookmark. The public collection grows when another reviewed guide is merged; no second publication list is maintained.

The site presents the collection as an illustrated book. The homepage is a cover and four-part table of contents. Each part lists its chapters, drawn from the canonical topic indexes; each available chapter has an opening, introduction and ordered guide contents. Chapters with no reviewed guides are marked Coming later. Part and chapter pages expose the book's shape without publishing draft guide content.

Each guide remains on its own stable reading page, with breadcrumbs, its chapter/guide position and expandable chapter contents. Previous/next guide links stay within the chapter. A completed chapter leads to the next chapter's opening; if that chapter is unwritten, the reader gets a clear pause instead of a jump across missing chapters. Partial chapters retain the canonical guide positions and explicitly describe their available pages.

Fonts and artwork are served locally. Guide text reflows on phones; wide comparisons scroll within their own region. Illustrations keep their original bytes and alt text. The image viewer opens at original size; without JavaScript, the link still opens the original image. Source/research/practice links go to GitHub. Links to unfinished guides in source prose are explicitly labeled as drafts on GitHub and are excluded from reading navigation.

## Preview locally

From the repository root:

```sh
python3 -m pip install -r site/requirements.txt
python3 scripts/build_site.py --out /tmp/the-way-we-build-preview --base-path ''
python3 -m http.server 8000 --directory /tmp/the-way-we-build-preview
```

Open `http://localhost:8000`. Choose a fresh output directory on each build. The default output is `_site/` with the Pages project prefix `/the-way-we-build`; `--base-path ''` is convenient for root-hosted local review. Use `--base-path /the-way-we-build` when testing the production subpath. Temporary exports and `_site/` are not source files and stay out of Git.

```sh
python3 -m unittest discover -s scripts -p test_build_site.py -v
python3 scripts/book.py --check
```

Publication tests check reviewed-only scope, canonical part/chapter order, chapter entry and ending behavior, partial-chapter positions, local links under the Pages prefix, image-byte preservation, missing-artwork failures and rendered content. These checks do not establish teaching quality. Review the rendered site at phone and desktop widths, open a full-size illustration, check keyboard/Escape navigation, and inspect a table and supporting screenshots before release.

The optional browser check uses Playwright (installed separately from the site's single build dependency). It serves the build temporarily and exercises 320, 390, 768 and 1440 px widths, the full-size viewer, keyboard focus, reading navigation and the JavaScript-free image link:

```sh
python3 -m pip install playwright
python3 -m playwright install chromium
python3 scripts/check_site_browser.py --screenshots /tmp/the-way-we-build-screenshots
```

Use `--site` and `--base-path` for a different build, or `--chromium /path/to/chromium` to reuse an installed browser. The screenshots remain outside the repository. Browser checks are a local release check; CI runs the publication tests and static build.

## GitHub Pages

After reviewing the PR, set **Settings → Pages → Build and deployment → Source → GitHub Actions** once. The [publishing workflow](../.github/workflows/publish-site.yml) builds and tests PRs and uploads a `github-pages` artifact for review; PRs do not deploy the public site. Download that artifact from the workflow run, extract the ZIP and its `artifact.tar`, then serve the extracted directory with `python3 -m http.server` (under `/the-way-we-build/` for the default build). Artifacts expire after seven days.

On a merge to `main`, the workflow rebuilds and deploys to `https://databiker.github.io/the-way-we-build/`. It can also be run manually from `main`. Only the deploy job receives Pages write and OIDC permissions. Repository settings and the first live deployment are separate from PR build validation; neither is established by a passing local build. For a future custom domain, adjust the base path and Pages configuration together.

The pipeline-monitoring walkthrough is a deliberately curated example on the separate How we build page. Parts, chapter introductions, guide contents and reading navigation are discovered automatically from the book indexes. No second chapter inventory is maintained. Edit presentation in `site/assets/` and `scripts/build_site.py`; edit guide content in its existing book folder. Keep procedural handoffs, hashes and production notes on GitHub rather than on reader pages.
