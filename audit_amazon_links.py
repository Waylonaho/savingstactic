import re
from pathlib import Path

TARGET_HTML_DIRS = ["tools", "tactics", "cvs", "earn"]
SCRIPT_DIRS = ["script", "scripts"]
WORKFLOWS_DIR = Path(".github/workflows")

AMAZON_PATTERN = re.compile(
    r"(amazon\.[a-z.]+|amzn\.to|amzn\.com|tag=)", re.IGNORECASE
)

# Heuristics for one-time fix, migration, upgrade, or content-generation scripts/workflows
SUSPICIOUS_NAME_PATTERN = re.compile(
    r"(fix[_-]|patch[_-]|migrat|upgrad|backfill|onetime|one[_-]time|cleanup|clean[_-]|"
    r"temp[_-]|tmp[_-]|hotfix|convert[_-]|rewrite[_-]|inject[_-]|add[_-]links|gen[_-]|"
    r"create[_-]|seed[_-]|bulk[_-])",
    re.IGNORECASE,
)

SUSPICIOUS_CONTENT_PATTERN = re.compile(
    r"(one[- ]time|once[- ]off|temporary script|do not run again|deprecated|"
    r"old_domain|upstaehq|viewinstaanon\.org|breachrepairkit|replace_all|regex\.sub)",
    re.IGNORECASE,
)

SCRIPT_EXTENSIONS = {".py", ".js", ".mjs", ".cjs", ".ts", ".tsx", ".sh", ".ps1"}
WORKFLOW_EXTENSIONS = {".yml", ".yaml"}


def audit_html_files(root_dir: Path) -> dict:
    missing_links = []
    has_links = []
    scanned_count = 0

    for folder in TARGET_HTML_DIRS:
        dir_path = root_dir / folder
        if not dir_path.exists():
            continue

        for html_file in sorted(dir_path.rglob("*.html")):
            scanned_count += 1
            content = html_file.read_text(encoding="utf-8", errors="ignore")
            matches = AMAZON_PATTERN.findall(content)
            rel_path = html_file.as_posix()
            if len(matches) == 0:
                missing_links.append(rel_path)
            else:
                has_links.append((rel_path, len(matches)))

    return {
        "scanned_count": scanned_count,
        "missing_links": missing_links,
        "has_links": has_links,
    }


def collect_script_files(root_dir: Path) -> list[Path]:
    found = []
    seen = set()

    # Check script/ or scripts/ folders recursively
    for folder in SCRIPT_DIRS:
        dir_path = root_dir / folder
        if dir_path.exists() and dir_path.is_dir():
            for file_path in sorted(dir_path.rglob("*")):
                if file_path.is_file() and file_path.suffix.lower() in SCRIPT_EXTENSIONS:
                    key = file_path.as_posix()
                    if key not in seen:
                        seen.add(key)
                        found.append(file_path)

    # Also check top-level script files in root (excluding this audit script itself)
    for file_path in sorted(root_dir.iterdir()):
        if (
            file_path.is_file()
            and file_path.suffix.lower() in SCRIPT_EXTENSIONS
            and file_path.name != "audit_amazon_links.py"
        ):
            key = file_path.as_posix()
            if key not in seen:
                seen.add(key)
                found.append(file_path)

    return found


def audit_scripts_and_workflows(root_dir: Path) -> dict:
    script_candidates = []
    all_scripts = []

    for script_path in collect_script_files(root_dir):
        rel_path = script_path.as_posix()
        all_scripts.append(rel_path)
        content = script_path.read_text(encoding="utf-8", errors="ignore")

        reasons = []
        if SUSPICIOUS_NAME_PATTERN.search(script_path.name):
            reasons.append("filename matches fix/upgrade/migration/one-off/generator pattern")
        if SUSPICIOUS_CONTENT_PATTERN.search(content):
            reasons.append("content contains one-off/migration/regex-rewrite indicators")

        # Flag small helper/one-off scripts in script/ that don't look like core build/audit tools
        line_count = len(content.splitlines())
        if "script/" in rel_path and line_count < 120 and not reasons:
            reasons.append(f"compact script in script/ ({line_count} lines) — verify if still needed")

        if reasons:
            script_candidates.append((rel_path, reasons))

    workflow_candidates = []
    all_workflows = []

    if WORKFLOWS_DIR.exists() and WORKFLOWS_DIR.is_dir():
        for wf_path in sorted(WORKFLOWS_DIR.iterdir()):
            if wf_path.is_file() and wf_path.suffix.lower() in WORKFLOW_EXTENSIONS:
                rel_path = wf_path.as_posix()
                all_workflows.append(rel_path)
                content = wf_path.read_text(encoding="utf-8", errors="ignore")

                reasons = []
                if SUSPICIOUS_NAME_PATTERN.search(wf_path.name):
                    reasons.append("workflow filename suggests one-off/fix/upgrade/generator task")
                if SUSPICIOUS_CONTENT_PATTERN.search(content):
                    reasons.append("workflow content references one-off/fix/migration/script task")
                if "workflow_dispatch" in content and wf_path.name != "audit-amazon.yml":
                    reasons.append("manual workflow_dispatch trigger — verify if one-time task")

                if reasons:
                    workflow_candidates.append((rel_path, reasons))

    return {
        "all_scripts": all_scripts,
        "script_candidates": script_candidates,
        "all_workflows": all_workflows,
        "workflow_candidates": workflow_candidates,
    }


def write_markdown_report(html_results: dict, code_results: dict, output_path: Path) -> None:
    lines = [
        "# Repository Cleanup & Amazon Associates Link Audit",
        "",
        "## 1. Cleanup Review Candidates (Verify Before Deleting)",
        "",
        f"- **Scripts scanned (`script/` & root):** {len(code_results['all_scripts'])}",
        f"- **Script cleanup candidates:** {len(code_results['script_candidates'])}",
        f"- **Workflows scanned (`.github/workflows/`):** {len(code_results['all_workflows'])}",
        f"- **Workflow cleanup candidates:** {len(code_results['workflow_candidates'])}",
        "",
        "### Script Candidates",
        "",
    ]

    if code_results["script_candidates"]:
        for path, reasons in code_results["script_candidates"]:
            lines.append(f"- `{path}` — {'; '.join(reasons)}")
    else:
        lines.append("- No obvious one-time script candidates flagged automatically.")

    lines.extend(["", "### All Scanned Scripts (For Manual Review)", ""])
    if code_results["all_scripts"]:
        for path in code_results["all_scripts"]:
            lines.append(f"- `{path}`")
    else:
        lines.append("- None found.")

    lines.extend(["", "### Workflow Candidates", ""])
    if code_results["workflow_candidates"]:
        for path, reasons in code_results["workflow_candidates"]:
            lines.append(f"- `{path}` — {'; '.join(reasons)}")
    else:
        lines.append("- No obvious one-time workflow candidates flagged automatically.")

    lines.extend(["", "### All Workflows in `.github/workflows/`", ""])
    if code_results["all_workflows"]:
        for path in code_results["all_workflows"]:
            lines.append(f"- `{path}`")
    else:
        lines.append("- None found.")

    lines.extend([
        "",
        "---",
        "",
        "## 2. Amazon Associates Link Audit",
        "",
        f"- **Total HTML files scanned:** {html_results['scanned_count']}",
        f"- **Pages with Amazon links/tags:** {len(html_results['has_links'])}",
        f"- **Pages missing Amazon links/tags:** {len(html_results['missing_links'])}",
        "",
        "### Pages With Zero Amazon Links",
        "",
    ])

    if html_results["missing_links"]:
        for path in html_results["missing_links"]:
            lines.append(f"- `{path}`")
    else:
        lines.append("- None! Every scanned HTML page has at least one Amazon match.")

    lines.extend(["", "### Pages With Existing Amazon Links", ""])
    for path, count in html_results["has_links"]:
        lines.append(f"- `{path}` ({count} match(es))")

    output_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    root = Path(".")
    html_results = audit_html_files(root)
    code_results = audit_scripts_and_workflows(root)
    report_file = root / "amazon_link_audit.md"
    write_markdown_report(html_results, code_results, report_file)

    print(f"Scanned {len(code_results['all_scripts'])} scripts and {len(code_results['all_workflows'])} workflows.")
    print(f"Flagged {len(code_results['script_candidates'])} script candidates and {len(code_results['workflow_candidates'])} workflow candidates.")
    print(f"Scanned {html_results['scanned_count']} HTML files; {len(html_results['missing_links'])} missing Amazon links.")


if __name__ == "__main__":
    main()
