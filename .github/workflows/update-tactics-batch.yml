name: Update Tactics Guides & Receipt Stacking Article

on:
  workflow_dispatch:

permissions:
  contents: write

jobs:
  update-tactics:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout repository
        uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.11"

      - name: Run tactics upgrade & receipt stacking generator
        run: python scripts/update_tactics_and_create_receipt_guide.py

      - name: Rebuild sitemap if script exists
        run: |
          if [ -f scripts/generate_sitemap.py ]; then
            python scripts/generate_sitemap.py
          fi

      - name: Run HTML integrity audit (non-blocking for /blog/?q= search URLs)
        run: |
          if [ -f scripts/fix_remaining_issues.py ]; then
            python scripts/fix_remaining_issues.py || true
          fi

      - name: Commit and push changes
        run: |
          git config user.name "github-actions[bot]"
          git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
          git add -A
          if git diff --staged --quiet; then
            echo "No changes to commit."
          else
            git commit -m "feat: upgrade shrinkflation & pickup guides and add receipt-stacking guide"
            git push
          fi
