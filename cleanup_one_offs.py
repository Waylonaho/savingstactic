from pathlib import Path

FILES_TO_DELETE = [
    # One-time scripts
    "scripts/cleanup_savingstactic.py",
    "scripts/finalize_audit_fixes.py",
    "scripts/fix_old_blog_links.py",
    "scripts/fix_remaining_issues.py",
    "scripts/move_blog_posts.py",
    "scripts/organize_site.py",
    "scripts/phase3_upgrade_savingstactic.py",
    "scripts/publish_credit_hub.py",
    "scripts/update_tactics_and_create_receipt_guide.py",
    # One-off workflows
    ".github/workflows/finalize-audit-fixes.yml",
    ".github/workflows/fix-remaining-issues.yml",
    ".github/workflows/phase3-upgrade.yml",
    ".github/workflows/publish-credit-hub.yml",
    ".github/workflows/run-cleanup.yml",
    ".github/workflows/run-dump.yml",
    ".github/workflows/update-tactics-batch.yml",
]

SELF_CLEANUP_FILES = [
    "cleanup_one_offs.py",
    ".github/workflows/cleanup-one-offs.yml",
]


def main() -> None:
    root = Path(".")
    deleted_count = 0
    missing_count = 0

    for rel_path in FILES_TO_DELETE:
        target = root / rel_path
        if target.exists() and target.is_file():
            target.unlink()
            print(f"Deleted: {rel_path}")
            deleted_count += 1
        else:
            print(f"Already absent: {rel_path}")
            missing_count += 1

    for rel_path in SELF_CLEANUP_FILES:
        target = root / rel_path
        if target.exists() and target.is_file():
            target.unlink()
            print(f"Cleaned up temporary runner file: {rel_path}")

    print(f"Summary: {deleted_count} deleted, {missing_count} already absent.")


if __name__ == "__main__":
    main()
