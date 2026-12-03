# Michael Scarborough: Technical Writing Portfolio

[![Prose lint (Vale)](https://github.com/MackMike/michael-scarborough-technical-writing-portfolio/actions/workflows/vale.yml/badge.svg)](https://github.com/MackMike/michael-scarborough-technical-writing-portfolio/actions/workflows/vale.yml)

This repository is the source for my technical writing portfolio, published at **[portfolio.macmike.net](https://portfolio.macmike.net)**. Every page is written in Markdown, built with MkDocs, and checked by the Vale prose linter on every push.

You can read every sample here on GitHub, including the Mermaid diagrams. The published site adds navigation, search, and a short "About this sample" page for each project.

## Samples

| Sample | Type | Read on GitHub | Read on the site |
| --- | --- | --- | --- |
| Troubleshooting Compliance Failures on Jamf-Managed Macs | Internal KB article | [Markdown](docs/projects/jamf-managed-mac-compliance-troubleshooting-article.md) | [Site](https://portfolio.macmike.net/projects/jamf-managed-mac-compliance-troubleshooting-article/) |
| Apache OpenOffice Technical Editing | Technical editing | [Markdown](docs/projects/openoffice-technical-editing.md) | [Site](https://portfolio.macmike.net/projects/openoffice-technical-editing/) |
| Getting Started with Your Managed Mac | End-user quick-start | [Markdown](docs/projects/managed-mac-onboarding-guide.md) | [Site](https://portfolio.macmike.net/projects/managed-mac-onboarding-guide/) |
| Managed Mac Onboarding in DITA | Structured authoring | [DITA source](docs/assets/pdfs/dita/managed-mac-onboarding/) | [Site](https://portfolio.macmike.net/projects/dita-managed-mac-onboarding/) |
| Migrate User Administrative Tool | Admin docs and script editing | [Markdown](docs/projects/migrate-user-administrative-tool.md) | [Site](https://portfolio.macmike.net/projects/migrate-user-administrative-tool/) |
| Troubleshooting VPN Certificate Issues on Managed macOS Devices | Internal KB article | [Markdown](docs/projects/vpn-certificate-troubleshooting-managed-macos.md) | [Site](https://portfolio.macmike.net/projects/vpn-certificate-troubleshooting-managed-macos/) |
| Reading List API | Developer documentation | [Markdown and OpenAPI](docs/projects/reading-list-api/) | [Site](https://portfolio.macmike.net/projects/reading-list-api/) |
| Atari Home Computer User Guide | Rewrite of my own early work | [Markdown](docs/projects/atari-user-guide.md) | [Site](https://portfolio.macmike.net/projects/atari-user-guide/) |

More about me: [About](https://portfolio.macmike.net/about/) · [Resume](https://portfolio.macmike.net/resume/) · [LinkedIn](https://www.linkedin.com/in/miscarborough/)

## Repository layout

- `docs/`: site pages (`index.md`, `about.md`, `resume.md`)
- `docs/projects/`: each sample, plus its "About this sample" page
- `docs/assets/pdfs/`: PDFs, images, scripts, and the DITA source and output
- `scripts/`: the DITA build script and stylesheet
- `mkdocs.yml`: site configuration and navigation
- `docs/CNAME`: the custom domain for GitHub Pages

## Build and publish the site

```bash
pip install mkdocs-material
mkdocs serve        # preview at http://127.0.0.1:8000
mkdocs gh-deploy    # build and publish to the gh-pages branch
```

## Prose linting with Vale

The Markdown pages in this repository are checked with [Vale](https://vale.sh/), a prose linter, using the Google developer documentation style guide as the base.

- **Config:** `.vale.ini` in the repository root
- **Style guide:** Google, downloaded with `vale sync` into `.vale/styles/`
- **Vocabulary:** product names and terms that Vale should accept are listed in `.vale/styles/config/vocabularies/Portfolio/accept.txt`
- **Automation:** a GitHub Action (`.github/workflows/vale.yml`) runs Vale on every push and pull request and reports results on the Checks tab. It is report-only and never blocks a change.

### Choices I made

- **Scope:** only `docs/*.md` and `docs/projects/*.md` are linted. Generated output, such as the DITA HTML, is excluded.
- **Alert level:** warnings and errors only, to keep the signal useful.
- **Rules turned off:** I turned off the Google rules for sentence-case headings, lowercase after colons, first-person pronouns, word-list substitutions, and spaced em dashes. The portfolio pages use title case, first person, and a macOS and developer vocabulary on purpose, so these rules mostly produce noise.

### Run it locally

```bash
brew install vale
vale sync
vale docs/projects docs/index.md docs/about.md docs/resume.md
```

## Build the DITA sample output

The DITA sample in `docs/assets/pdfs/dita/managed-mac-onboarding/` is published as HTML5 with the DITA Open Toolkit. Rebuild it before building the site:

```bash
brew install dita-ot
scripts/build-dita-onboarding.sh
mkdocs build
```

The stylesheet is in `scripts/dita-style/portfolio.css`.
