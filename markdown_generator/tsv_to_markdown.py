"""Read explicit TSV inputs and write Markdown to a chosen directory."""

import argparse
import csv
from datetime import date
import json
from pathlib import Path
import re
from tempfile import TemporaryDirectory


def permalink(section, stem):
    path = f"/{section}/{stem}"
    # A directory URL tells Jekyll to render an HTML index for dotted slugs.
    return path + "/" if "." in stem else path


def markdown(metadata, paragraphs):
    front_matter = []
    for key, value in metadata.items():
        if not value:
            continue
        scalar = (
            value.isoformat()
            if isinstance(value, date)
            else json.dumps(value, ensure_ascii=False)
        )
        front_matter.append(f"{key}: {scalar}")
    return "\n".join(["---", *front_matter, "---", "", "\n\n".join(paragraphs), ""])


def read_documents(input_path, date_column, required_columns, render):
    documents = {}
    with input_path.open(encoding="utf-8-sig", newline="") as source:
        reader = csv.DictReader(source, dialect="excel-tab", strict=True)
        headers = reader.fieldnames or []
        if len(headers) != len(set(headers)):
            raise ValueError("TSV header contains duplicate columns")
        required = {"title", "url_slug", date_column, *required_columns}
        missing = required - set(headers)
        if missing:
            raise ValueError(f"missing TSV columns: {', '.join(sorted(missing))}")

        for fields in reader:
            line = reader.line_num
            if None in fields:
                raise ValueError(f"TSV line {line}: more fields than columns")
            row = {key: value if value and value.strip() else "" for key, value in fields.items()}
            empty = [key for key in sorted(required) if not row[key]]
            if empty:
                raise ValueError(f"TSV line {line}: missing values for {', '.join(empty)}")

            date_text = row[date_column].strip()
            try:
                day = date.fromisoformat(date_text)
            except ValueError:
                day = None
            if day is None or day.isoformat() != date_text:
                raise ValueError(
                    f"TSV line {line}: {date_column} must be a date in YYYY-MM-DD format"
                )

            slug = row["url_slug"].strip()
            if not re.fullmatch(r"[\w-]+(?:\.[\w-]+)*", slug):
                raise ValueError(
                    f"TSV line {line}: url_slug must contain letters, digits, hyphens, "
                    "underscores, or periods between segments"
                )

            stem = f"{day.isoformat()}-{slug}"
            filename = f"{stem}.md"
            if filename in documents:
                raise ValueError(f"TSV line {line}: duplicate date and url_slug for {filename}")
            documents[filename] = render(row, day, stem)
    return documents


def run_generator(description, date_column, render, required_columns=()):
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("--input", required=True, type=Path, help="UTF-8 TSV input file")
    parser.add_argument("--output-dir", required=True, type=Path, help="directory for generated Markdown")
    args = parser.parse_args()

    try:
        documents = read_documents(args.input, date_column, required_columns, render)
        args.output_dir.mkdir(parents=True, exist_ok=True)
        with TemporaryDirectory(dir=args.output_dir, prefix=".generator-") as temporary:
            staging = Path(temporary)
            for filename, content in documents.items():
                (staging / filename).write_text(content, encoding="utf-8")
            for filename in documents:
                (staging / filename).replace(args.output_dir / filename)
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))

    print(f"Generated {len(documents)} Markdown files in {args.output_dir}")
