# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Academic personal website for Zu-Cheng Chen (陈祖成), built on the academicpages Jekyll template (forked from Minimal Mistakes theme). Hosted on GitHub Pages at https://zuchengchen.github.io.

## Common Commands

### Local Development

Use Ruby 3.4 and Bundler with `Gemfile.lock`.

```bash
# Install dependencies
BUNDLE_FROZEN=1 bundle install

# Serve locally with live reload (localhost:4000)
bundle exec jekyll serve --livereload --config _config.yml,_config.dev.yml

# Production build
JEKYLL_ENV=production bundle exec jekyll build
```

### JavaScript Build
```bash
npm run build:js    # Minify JavaScript
npm run watch:js    # Watch for JS changes
```

### Content Generation

From the repository root, use Python 3 and pass your TSV input and a temporary output directory.

```bash
python3 markdown_generator/publications.py --input /path/to/publications.tsv --output-dir /tmp/site-publications
python3 markdown_generator/talks.py --input /path/to/talks.tsv --output-dir /tmp/site-talks
```

## Architecture

### Jekyll Collections
- `_publications/` - Academic papers (markdown with YAML front matter)
- `_talks/` - Conference presentations
- `_teaching/` - Teaching materials
- `_portfolio/` - Project portfolio
- `_posts/` - Blog posts

### Key Configuration
- `_config.yml` - Main site configuration (author info, collections, defaults)
- `_config.dev.yml` - Development overrides (localhost URL, analytics disabled)
- `_data/navigation.yml` - Main menu navigation (Chinese labels)

### Template Structure
- `_layouts/` - Page templates (default.html, single.html, talk.html, archive.html)
- `_includes/` - Reusable components (author-profile, head, footer, analytics)
- `_sass/` - Stylesheet source files

### Static Assets
- `files/` - Downloadable files (PDFs, etc.) served at /files/filename
- `images/` - Image assets
- `assets/` - CSS, JS, fonts

## Content Workflow

1. Maintain the Markdown and YAML front matter in `_publications/` and `_talks/`.
2. For TSV imports, generate into a separate directory and review the records before adding them to the site collections. The bundled TSV files are examples.
3. Build with Jekyll to validate the records and review the preview before publishing.
