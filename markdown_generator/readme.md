# Generate Jekyll pages from TSV

The two bundled TSV files contain sample records. From the project root, run either generator with Python 3 and write the examples to a temporary directory.

```bash
output_dir=$(mktemp -d)
python3 markdown_generator/publications.py --input markdown_generator/publications.tsv --output-dir "$output_dir/publications"
python3 markdown_generator/talks.py --input markdown_generator/talks.tsv --output-dir "$output_dir/talks"
```

For real content, point `--input` to your own UTF-8 TSV. Review the generated Markdown before copying the records to `_publications/` or `_talks/`. Relative input and output paths use the directory where you run the command.

Publication TSV files require `pub_date`, `title`, `url_slug`, `venue`, and `citation`. They also accept `excerpt` and `paper_url`. Talk TSV files require `date`, `title`, and `url_slug`. They also accept `type`, `venue`, `location`, `talk_url`, and `description`. An empty talk type defaults to `Talk`.

Use `YYYY-MM-DD` dates and give each date and slug pair a unique value. Slugs can contain letters, digits, hyphens, underscores, and periods between segments. The generated filename is `YYYY-MM-DD-url_slug.md`.
