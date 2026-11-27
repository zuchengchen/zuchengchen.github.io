"""Generate Jekyll publication pages from TSV."""

from html import escape

from tsv_to_markdown import markdown, permalink, run_generator


def render_publication(row, day, stem):
    excerpt = row.get("excerpt", "")
    paper_url = row.get("paper_url", "")
    citation = row["citation"]
    metadata = {
        "title": row["title"],
        "collection": "publications",
        "permalink": permalink("publication", stem),
        "date": day,
        "venue": row["venue"],
        "excerpt": excerpt,
        "paperurl": paper_url,
        "citation": citation,
    }
    paragraphs = []
    if paper_url:
        paragraphs.append(f'<a href="{escape(paper_url)}">Download paper here</a>')
    if excerpt:
        paragraphs.append(excerpt)
    paragraphs.append(f"Recommended citation: {citation}")
    return markdown(metadata, paragraphs)


if __name__ == "__main__":
    run_generator(
        "Generate Jekyll publication pages from TSV.",
        "pub_date",
        render_publication,
        required_columns=("venue", "citation"),
    )
