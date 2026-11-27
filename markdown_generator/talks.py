"""Generate Jekyll talk pages from TSV."""

from html import escape

from tsv_to_markdown import markdown, permalink, run_generator


def render_talk(row, day, stem):
    metadata = {
        "title": row["title"],
        "collection": "talks",
        "type": row.get("type") or "Talk",
        "permalink": permalink("talks", stem),
        "date": day,
        "venue": row.get("venue"),
        "location": row.get("location"),
    }
    paragraphs = []
    talk_url = row.get("talk_url", "")
    if talk_url:
        paragraphs.append(f'<a href="{escape(talk_url)}">More information here</a>')
    if row.get("description"):
        paragraphs.append(row["description"])
    return markdown(metadata, paragraphs)


if __name__ == "__main__":
    run_generator("Generate Jekyll talk pages from TSV.", "date", render_talk)
