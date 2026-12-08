"""
Processes downloaded ChatGPT face sheets into the faces catalog and pushes to GitHub.

  cd templates-server
  python tools/process_faces.py .

Looks for sheets in <repo>/faces/sheets/*.png (or .jpg, .webp).
Each filename must match one of the SHEETS entries below.
Already-processed sheets are skipped (category already in faces/catalog.json).

NOTE: All face template IDs use the "fj-" prefix so the app knows to return
to the Faces tab (not the main Journey tab) after finishing a stage.
"""
import json
import os
import subprocess
import sys

# Sheet filename → (category_id, category_name, difficulty, journey_chapter_id, journey_chapter_title)
SHEETS = [
    ("fj-shapes",      "Face Shapes",    "easy",     "fj-shapes-ch",     "Face Shapes"),
    ("fj-baby",        "Baby Faces",     "easy",     "fj-baby-ch",       "Baby Faces"),
    ("fj-kids",        "Kids Faces",     "easy",     "fj-kids-ch",       "Kids Faces"),
    ("fj-teen",        "Teen Faces",     "medium",   "fj-teen-ch",       "Teen Faces"),
    ("fj-male",        "Male Adults",    "medium",   "fj-male-ch",       "Male Adults"),
    ("fj-female",      "Female Adults",  "medium",   "fj-female-ch",     "Female Adults"),
    ("fj-beard",       "Bearded Men",    "medium",   "fj-beard-ch",      "Bearded Men"),
    ("fj-expressions", "Expressions",   "medium",   "fj-expr-ch",       "Expressions"),
    ("fj-middle",      "Middle Aged",    "detailed", "fj-middle-ch",     "Middle Aged"),
    ("fj-elderly",     "Elderly Faces",  "detailed", "fj-elderly-ch",    "Elderly Faces"),
    ("fj-profile",     "Side Profiles",  "detailed", "fj-profile-ch",    "Side Profiles"),
    ("fj-diverse",     "Diverse Faces",  "detailed", "fj-diverse-ch",    "Diverse Faces"),
]

FACES_SUBDIR = "faces"
SHEETS_DIR   = "sheets"
CUT_DIR      = "cut_tmp"


def run(cmd, cwd):
    print(f"\n>>> {' '.join(cmd)}")
    result = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    if result.stdout: print(result.stdout.rstrip())
    if result.stderr: print(result.stderr.rstrip())
    if result.returncode != 0:
        raise RuntimeError(f"Command failed: {' '.join(cmd)}")


def catalog_path(repo):
    return os.path.join(repo, FACES_SUBDIR, "catalog.json")


def catalog_category_ids(repo):
    path = catalog_path(repo)
    if not os.path.exists(path):
        return set()
    data = json.load(open(path, encoding="utf-8"))
    return {c["id"] for c in data.get("categories", [])}


def catalog_journey_chapter_ids(repo):
    path = catalog_path(repo)
    if not os.path.exists(path):
        return set()
    data = json.load(open(path, encoding="utf-8"))
    return {ch["id"] for ch in data.get("journey", [])}


def catalog_template_ids_for_category(repo, cat_id):
    path = catalog_path(repo)
    data = json.load(open(path, encoding="utf-8"))
    for c in data["categories"]:
        if c["id"] == cat_id:
            return [t["id"] for t in c["templates"]]
    return []


def find_sheet(repo, cat_id):
    sheets_dir = os.path.join(repo, FACES_SUBDIR, SHEETS_DIR)
    if not os.path.isdir(sheets_dir):
        return None
    for ext in (".png", ".jpg", ".jpeg", ".webp"):
        p = os.path.join(sheets_dir, cat_id + ext)
        if os.path.exists(p):
            return p
    return None


def main():
    repo = os.path.abspath(sys.argv[1])
    tools = os.path.dirname(os.path.abspath(__file__))
    faces_dir = os.path.join(repo, FACES_SUBDIR)
    existing = catalog_category_ids(repo)
    added_any = False

    for cat_id, cat_name, difficulty, *_ in SHEETS:
        sheet = find_sheet(repo, cat_id)
        if sheet is None:
            print(f"\n[skip] {cat_id}: no sheet in {FACES_SUBDIR}/{SHEETS_DIR}/")
            continue
        if cat_id in existing:
            print(f"\n[skip] {cat_id}: already in catalog")
            continue

        print(f"\n{'='*50}")
        print(f"Processing: {cat_name}  ({cat_id})")
        print(f"{'='*50}")

        cut_out = os.path.join(faces_dir, CUT_DIR, cat_id)
        os.makedirs(cut_out, exist_ok=True)

        # Step 1: cut sheet into 9 individual WebP files (always 3x3 grid)
        run(["python", os.path.join(tools, "cut_sheet.py"), sheet, cut_out, "3x3"], cwd=repo)

        # Step 2: add to faces/catalog.json  (pass faces_dir as the "repo root" for catalog.json)
        run(["python", os.path.join(tools, "add_templates.py"),
             faces_dir, cut_out, cat_id, cat_name, "-", difficulty], cwd=repo)

        added_any = True
        existing.add(cat_id)

    # Step 3: set/update Journey chapters
    print(f"\n{'='*50}")
    print("Setting Journey chapters...")
    print(f"{'='*50}")

    for cat_id, _, _, chapter_id, chapter_title in SHEETS:
        if cat_id not in existing:
            continue
        template_ids = catalog_template_ids_for_category(repo, cat_id)
        if len(template_ids) < 2:
            print(f"[skip chapter] {chapter_id}: fewer than 2 stages")
            continue
        if chapter_id in catalog_journey_chapter_ids(repo):
            print(f"[skip chapter] {chapter_id}: already published")
            continue
        run(["python", os.path.join(tools, "set_chapter.py"),
             faces_dir, chapter_id, chapter_title] + template_ids, cwd=repo)

    if not added_any:
        print("\nNothing new to add. Drop sheet images into 'faces/sheets/' and re-run.")
        return

    # Step 4: git commit and push
    print(f"\n{'='*50}")
    print("Committing and pushing...")
    print(f"{'='*50}")
    run(["git", "add", "-A"], cwd=repo)
    run(["git", "commit", "-m", "Add face drawing categories and journey chapters"], cwd=repo)
    run(["git", "push"], cwd=repo)
    print("\nDone! Cloudflare will auto-deploy in ~1 minute.")


if __name__ == "__main__":
    main()
