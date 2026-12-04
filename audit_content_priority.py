import re
from html.parser import HTMLParser
from pathlib import Path

TARGET_DIRS = ["tools", "tactics", "cvs", "earn", "credit"]
SKIP_FILES = {"index.html"}

HYPE_PATTERN = re.compile(
    r"(claim\s+(your\s+)?free|act\s+now|limited\s+time\s+only|secret\s+hack|"
    r"free\s+money\s+now|guaranteed\s+cash|get\s+rich|!!!)",
    re.IGNORECASE,
)
OLD_THEME_PATTERN = re.compile(r"\b(bg-blue-600|text-blue-600|bg-gray-50|text-gray-800)\b")
AMAZON_PATTERN = re.compile(r"(amazon\.[a-z.]+|amzn\.to|amzn\.com|tag=)", re.IGNORECASE)
DISCLOSURE_PATTERN = re.compile(r"(disclosure|affiliate|commission|referral\s+bonus)", re.IGNORECASE)


class TextExtractor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.text_parts = []
        self.skip_depth = 0
        self.h2_count = 0
        self.table_count = 0
        self.list_count = 0

    def handle_starttag(self, tag, attrs):
        if tag in {"script", "style", "nav", "header", "footer"}:
            self.skip_depth += 1
        elif self.skip_depth == 0:
            if tag == "h2":
                self.h2_count += 1
            elif tag == "table":
                self.table_count += 1
            elif tag in {"ul", "ol"}:
                self.list_count += 1

    def handle_endtag(self, tag):
        if tag in {"script", "style", "nav", "header", "footer"} and self.skip_depth > 0:
            self.skip_depth -= 1

    def handle_data(self, data):
        if self.skip_depth == 0:
            stripped = data.strip()
            if stripped:
                self.text_parts.append(stripped)


def analyze_file(html_path: Path) -> dict:
    raw = html_path.read_text(encoding="utf-8", errors="ignore")
    parser = TextExtractor()
    parser.feed(raw)

    body_text = " ".join(parser.text_parts)
    words = body_text.split()
    word_count = len(words)

    score = 0
    issues = []

    # 1. Word count check
    if word_count < 350:
        score += 5
        issues.append(f"Very thin content ({word_count} words)")
    elif word_count < 550:
        score += 3
        issues.append(f"Short article ({word_count} words — could use deeper examples)")

    # 2. Old color scheme check
    if OLD_THEME_PATTERN.search(raw):
        score += 3
        issues.append("Old blue/gray theme (needs emerald-700 + slate update)")

    # 3. Hype / spammy phrasing check
    hype_matches = HYPE_PATTERN.findall(body_text)
    if hype_matches:
        score += 3
        issues.append(f"Hype/spammy phrasing detected ({len(hype_matches)} match(es))")

    # 4. Readability & formatting check
    if parser.h2_count < 2:
        score += 2
        issues.append(f"Weak section structure (only {parser.h2_count} H2 heading(s))")
    if parser.table_count == 0 and parser.list_count == 0:
        score += 2
        issues.append("Wall of text (no tables or bulleted/numbered lists)")

    # 5. Trust & SEO signals
    if not DISCLOSURE_PATTERN.search(raw):
        score += 2
        issues.append("Missing affiliate/editorial disclosure")
    if "application/ld+json" not in raw:
        score += 1
        issues.append("Missing JSON-LD schema")

    # 6. Amazon link status (informational + minor weight)
    has_amazon = bool(AMAZON_PATTERN.search(raw))
    if not has_amazon:
        score += 1
        issues.append("No Amazon links yet")

    return {
        "path": html_path.as_posix(),
        "score": score,
        "word_count": word_count,
        "has_amazon": has_amazon,
        "issues": issues,
    }


def main() -> None:
    root = Path(".")
    results = []

    for folder in TARGET_DIRS:
        dir_path = root / folder
        if not dir_path.exists():
            continue
        for html_file in sorted(dir_path.rglob("*.html")):
            if html_file.name in SKIP_FILES:
                continue
            results.append(analyze_file(html_file))

    # Sort highest priority score first, then lowest word count
    results.sort(key=lambda r: (-r["score"], r["word_count"], r["path"]))

    lines = [
        "# Content & Visual Upgrade Priority Queue",
        "",
        f"- **Total articles/tools audited:** {len(results)}",
        f"- **High Priority (Score 8+):** {sum(1 for r in results if r['score'] >= 8)}",
        f"- **Medium Priority (Score 4–7):** {sum(1 for r in results if 4 <= r['score'] <= 7)}",
        f"- **Low Priority / Polish Only (Score 0–3):** {sum(1 for r in results if r['score'] <= 3)}",
        "",
        "## Ranked Touch-Up List (Worst First → Best Last)",
        "",
    ]

    for idx, item in enumerate(results, start=1):
        amazon_tag = "Has Amazon" if item["has_amazon"] else "No Amazon"
        lines.append(
            f"### {idx}. `{item['path']}` — Priority Score: **{item['score']}** ({item['word_count']} words | {amazon_tag})"
        )
        if item["issues"]:
            for issue in item["issues"]:
                lines.append(f"- {issue}")
        else:
            lines.append("- Clean design, good depth, and solid structure.")
        lines.append("")

    report_path = root / "content_priority_audit.md"
    report_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"Audited {len(results)} pages and wrote content_priority_audit.md")


if __name__ == "__main__":
    main()
