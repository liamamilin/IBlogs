"""Index standalone HTML pages that Quarto copies as resources."""

import json
import os
import re
from html import unescape
from pathlib import Path
from xml.etree import ElementTree


def index_html_posts(output):
    feed = output / "index.xml"
    if not feed.exists():
        return

    rss = feed.read_text()
    channel = ElementTree.fromstring(rss).find("channel")
    base_url = channel.findtext("link")
    search = output / "search.json"
    entries = json.loads(search.read_text())
    sitemap = output / "sitemap.xml"
    urls = sitemap.read_text()

    for page in sorted((output / "posts").glob("*/index.html")):
        html = page.read_text()
        if '<meta name="generator" content="quarto-' in html:
            continue

        path = page.relative_to(output).as_posix()
        title = unescape(re.search(r"<title>(.*?)</title>", html).group(1))
        url = base_url + path
        # Quarto uses the home URL for both RSS fields on YAML listing items.
        for item, metadata in zip(re.findall(r"<item>.*?</item>", rss, re.DOTALL), channel.findall("item")):
            if metadata.findtext("title") == title:
                rss = rss.replace(item, item.replace(f">{base_url}<", f">{url}<"))

        if f"<loc>{url}</loc>" not in urls:
            urls = urls.replace("</urlset>", f"  <url><loc>{url}</loc></url>\n</urlset>")

        body = html.split("<body>", 1)[1].split("</body>", 1)[0]
        text = unescape(re.sub(r"<[^>]+>", " ", body))
        entries = [entry for entry in entries if entry["objectID"] != path]
        entries.append({
            "objectID": path,
            "href": path,
            "title": title,
            "section": "",
            "text": " ".join(text.split()),
        })

    feed.write_text(rss)
    sitemap.write_text(urls)
    search.write_text(json.dumps(entries, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    index_html_posts(Path(os.environ["QUARTO_PROJECT_OUTPUT_DIR"]))
