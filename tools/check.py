"""Checks catalog.json and the mods in mods/ (run: python3 tools/check.py).

Mirrors the game's own load rules (scripts/mods.gd): a mod is a JSON object with a lower-case
id, a name and only known tables. Prints every problem and exits with 1 when there is one.
"""
import json
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TABLES = {"items", "goods", "cultures", "troop_slots", "troops", "bandit_troops", "bandit_look", "places",
          "lord_names", "soldier_names", "biome_goods", "buildings", "fief_buildings", "lord_gear", "skills",
          "workshops", "quests", "ships", "companions", "kin_names", "siege_engines"}
GOALS = {"visit", "deliver", "win", "gold", "level", "renown", "talk", "defeat", "none"}
RAW = "https://raw.githubusercontent.com/albayemre-maker/throneborn-mods/main/"
errors = []


def check_mod(name, text):
    try:
        m = json.loads(text)
    except json.JSONDecodeError as e:
        errors.append(f"{name}: not valid JSON (line {e.lineno}: {e.msg})")
        return None
    if not isinstance(m, dict):
        errors.append(f"{name}: must be a JSON object")
        return None
    if not re.fullmatch(r"[a-z_][a-z0-9_]*", str(m.get("id", ""))):
        errors.append(f"{name}: id must be lower-case letters, digits and _")
    if not m.get("name"):
        errors.append(f"{name}: name is missing")
    tables = m.get("tables", {})
    if not isinstance(tables, dict):
        errors.append(f"{name}: tables must be an object")
        return m
    for t, rows in tables.items():
        if t not in TABLES:
            errors.append(f"{name}: unknown table {t}")
        elif not isinstance(rows, dict):
            errors.append(f"{name}: table {t} must be an object")
    for t in m.get("replace", []):
        if t not in TABLES:
            errors.append(f"{name}: cannot replace unknown table {t}")
    places = [p for v in tables.get("places", {}).values() if isinstance(v, list) for p in v]
    lords = [p for v in tables.get("lord_names", {}).values() if isinstance(v, list) for p in v]
    quests = tables.get("quests", {})
    for qid, q in quests.items() if isinstance(quests, dict) else []:
        if not isinstance(q, dict):
            continue
        g = q.get("goal", "none")
        if g not in GOALS:
            errors.append(f"{name}: quest {qid} has unknown goal {g}")
        if not q.get("title"):
            errors.append(f"{name}: quest {qid} has no title")
        for a in q.get("after", []):
            if a not in quests:
                errors.append(f"{name}: quest {qid} waits for unknown step {a}")
        if g in ("visit", "deliver", "gold") and places and q.get("place") not in places:
            errors.append(f"{name}: quest {qid} names unknown place {q.get('place')}")
        if g in ("talk", "defeat") and lords and q.get("lord") not in lords:
            errors.append(f"{name}: quest {qid} names unknown lord {q.get('lord')}")
    return m


def main():
    mods = {}
    for f in sorted((ROOT / "mods").glob("*")):
        if f.suffix == ".json":
            m = check_mod(f.name, f.read_text(encoding="utf-8"))
        elif f.suffix == ".zip":
            with zipfile.ZipFile(f) as z:
                inner = [n for n in z.namelist() if n.split("/")[-1] == "mod.json"]
                if not inner:
                    errors.append(f"{f.name}: mod.json is missing in the zip")
                    continue
                m = check_mod(f.name, z.read(inner[0]).decode("utf-8"))
        else:
            continue
        if m:
            mods[f.name] = m
    try:
        cat = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        errors.append(f"catalog.json: not valid JSON (line {e.lineno}: {e.msg})")
        cat = {"mods": []}
    seen = set()
    for e in cat.get("mods", []):
        eid = e.get("id", "")
        for k in ("id", "name", "author", "version", "description", "url"):
            if not e.get(k):
                errors.append(f"catalog.json: entry {eid or '?'} has no {k}")
        if eid in seen:
            errors.append(f"catalog.json: id {eid} is listed twice")
        seen.add(eid)
        url = str(e.get("url", ""))
        if not url.startswith("https://") or not (url.endswith(".json") or url.endswith(".zip")):
            errors.append(f"catalog.json: {eid} url must be https and end in .json or .zip")
        if url.startswith(RAW):
            local = url[len(RAW):]
            if not (ROOT / local).exists():
                errors.append(f"catalog.json: {eid} points to {local}, which is not in this repository")
            elif Path(local).name in mods and mods[Path(local).name].get("id") != eid:
                errors.append(f"catalog.json: {eid} does not match the id inside {local}")
    for e in errors:
        print("ERROR", e)
    print(f"{len(mods)} mods, {len(cat.get('mods', []))} catalog entries, {len(errors)} problems")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
