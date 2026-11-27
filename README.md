A Github Pages template for academic websites. This was forked (then detached) by [Stuart Geiger](https://github.com/staeiou) from the [Minimal Mistakes Jekyll Theme](https://mmistakes.github.io/minimal-mistakes/), which is © 2016 Michael Rose and released under the MIT License. See LICENSE.md.

I think I've got things running smoothly and fixed some major bugs, but feel free to file issues or make pull requests if you want to improve the generic template / theme.

# Instructions

1. Register a GitHub account if you don't have one and confirm your e-mail (required!)
1. Fork [this repository](https://github.com/academicpages/academicpages.github.io) by clicking the "fork" button in the top right. 
1. Go to the repository's settings (rightmost item in the tabs that start with "Code", should be below "Unwatch"). Rename the repository "[your GitHub username].github.io", which will also be your website's URL.
1. Set site-wide configuration and create content & metadata (see below -- also see [this set of diffs](http://archive.is/3TPas) showing what files were changed to set up [an example site](https://getorg-testacct.github.io) for a user with the username "getorg-testacct")
1. Upload any files (like PDFs, .zip files, etc.) to the files/ directory. They will appear at https://[your GitHub username].github.io/files/example.pdf.  
1. Check status by going to the repository settings, in the "GitHub pages" section
1. Maintain publication and talk records in `_publications/` and `_talks/`. See the content generation commands below to import your own TSV files.

See more info at https://academicpages.github.io/

## Local development

Use Ruby 3.4 and Bundler. Install the versions recorded in `Gemfile.lock` and start the preview from the repository root.

```sh
BUNDLE_FROZEN=1 bundle install
bundle exec jekyll serve --livereload --config _config.yml,_config.dev.yml
```

Open `http://localhost:4000/`. For a production build, run `JEKYLL_ENV=production bundle exec jekyll build`. The site treats invalid YAML front matter as a build error.

## Content generation

With Python 3, run the scripts from the repository root with your TSV files and an output directory outside the site.

```sh
python3 markdown_generator/publications.py --input /path/to/publications.tsv --output-dir /tmp/site-publications
python3 markdown_generator/talks.py --input /path/to/talks.tsv --output-dir /tmp/site-talks
```

The TSV files in `markdown_generator/` are examples. Review the generated Markdown before moving it into the publication or talk collection.

# Changelog -- bugfixes and enhancements

There is one logistical issue with a ready-to-fork template theme like academic pages that makes it a little tricky to get bug fixes and updates to the core theme. If you fork this repository, customize it, then pull again, you'll probably get merge conflicts. If you want to save your various .yml configuration files and markdown files, you can delete the repository and fork it again. Or you can manually patch. 

To support this, all changes to the underlying code appear as a closed issue with the tag 'code change' -- get the list [here](https://github.com/academicpages/academicpages.github.io/issues?q=is%3Aclosed%20is%3Aissue%20label%3A%22code%20change%22%20). Each issue thread includes a comment linking to the single commit or a diff across multiple commits, so those with forked repositories can easily identify what they need to patch.
