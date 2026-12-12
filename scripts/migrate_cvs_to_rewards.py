import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OLD_DIR = ROOT / "cvs"
NEW_DIR = ROOT / "rewards"

TEXT_EXTS = {".html", ".htm", ".xml", ".js", ".json", ".txt", ".md", ".css", ".yml", ".yaml"}
SKIP_DIRS = {".git", "node_modules", "__pycache__"}


def move_folder():
  if not OLD_DIR.exists():
    print(f"'{OLD_DIR.name}/' not found; skipping move.")
    return

  NEW_DIR.mkdir(parents=True, exist_ok=True)
  for item in OLD_DIR.rglob("*"):
    rel = item.relative_to(OLD_DIR)
    dest = NEW_DIR / rel
    if item.is_dir():
      dest.mkdir(parents=True, exist_ok=True)
    else:
      dest.parent.mkdir(parents=True, exist_ok=True)
      shutil.move(str(item), str(dest))

  shutil.rmtree(OLD_DIR, ignore_errors=True)
  print(f"Moved '{OLD_DIR.name}/' -> '{NEW_DIR.name}/'")


def replace_references():
  updated = 0
  for path in ROOT.rglob("*"):
    if not path.is_file():
      continue
    if any(part in SKIP_DIRS for part in path.parts):
      continue
    if path.resolve() == Path(__file__).resolve():
      continue
    if path.suffix.lower() not in TEXT_EXTS:
      continue

    raw = path.read_text(encoding="utf-8", errors="ignore")
    # Replace /cvs followed by /, ", ', <, whitespace, ?, #, or end-of-string
    new_text = re.sub(r"/cvs(?=[/'\"<\s?#]|$)", "/rewards", raw)

    if new_text != raw:
      path.write_text(new_text, encoding="utf-8")
      updated += 1
      print(f"Updated: {path.relative_to(ROOT)}")

  print(f"Files updated: {updated}")


def update_vercel_json():
  vj_path = ROOT / "vercel.json"
  if not vj_path.exists():
    print("vercel.json not found; skipping.")
    return

  data = json.loads(vj_path.read_text(encoding="utf-8"))

  new_rewrites = []
  has_rewards = False
  has_rewards_slash = False
  for rw in data.get("rewrites", []):
    src = re.sub(r"/cvs(?=[/'\"<\s?#]|$)", "/rewards", rw.get("source", ""))
    dst = re.sub(r"/cvs(?=[/'\"<\s?#]|$)", "/rewards", rw.get("destination", ""))
    if src == "/rewards":
      has_rewards = True
    if src == "/rewards/":
      has_rewards_slash = True
    new_rewrites.append({"source": src, "destination": dst})

  if not has_rewards:
    new_rewrites.insert(0, {"source": "/rewards", "destination": "/rewards/index.html"})
  if not has_rewards_slash:
    new_rewrites.insert(1, {"source": "/rewards/", "destination": "/rewards/index.html"})

  data["rewrites"] = new_rewrites

  new_redirects = []
  for rd in data.get("redirects", []):
    item = dict(rd)
    if "source" in item:
      item["source"] = re.sub(r"/cvs(?=[/'\"<\s?#]|$)", "/rewards", item["source"])
    if "destination" in item:
      item["destination"] = re.sub(r"/cvs(?=[/'\"<\s?#]|$)", "/rewards", item["destination"])
    new_redirects.append(item)

  data["redirects"] = new_redirects
  vj_path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
  print("Updated vercel.json.")


if __name__ == "__main__":
  move_folder()
  replace_references()
  update_vercel_json()
