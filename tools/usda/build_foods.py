#!/usr/bin/env python3
"""Build site/foods-usda.json, the food list Life searches, from the USDA's FoodData Central.

Source: FNDDS ("Survey foods"), the USDA's table of foods as people actually eat them (about 5,400 foods,
each with nutrients per 100 g and household portions like "1 slice" or "1 cup"). FoodData Central data is
public domain (CC0): https://fdc.nal.usda.gov/

Run by .github/workflows/usda-foods.yml (the container that edits the app can't reach the USDA site).
  python3 tools/usda/build_foods.py              # download the newest FNDDS JSON and write the file
  python3 tools/usda/build_foods.py --zip f.zip  # use a zip you already downloaded
"""
import json, re, sys, os, io, zipfile, urllib.request, datetime
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
OUT = "site/foods-usda.json"
PAGE = "https://fdc.nal.usda.gov/download-datasets"
# Newest first. The download page is checked first; these are the fallbacks if its layout changes.
KNOWN = ["https://fdc.nal.usda.gov/fdc-datasets/FoodData_Central_survey_food_json_2024-10-31.zip",
         "https://fdc.nal.usda.gov/fdc-datasets/FoodData_Central_survey_food_json_2022-10-28.zip"]
UA = {"User-Agent": "Mozilla/5.0 (rampart food data build)"}

def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=300) as r: return r.read()

def find_zip():
    urls = []
    for page in (PAGE, PAGE + ".html", "https://fdc.nal.usda.gov/download-datasets.html"):
        try:
            html = get(page).decode("utf-8", "replace")
            urls += sorted(set(re.findall(r'[\w:/.\-]*FoodData_Central_survey_food_json_[\d\-]+\.zip', html)), reverse=True)
        except Exception as e: print("page", page, e)
    urls = [u if u.startswith("http") else "https://fdc.nal.usda.gov/" + u.lstrip("/") for u in urls]
    for u in urls + KNOWN:
        try:
            print("trying", u); data = get(u); print("got", len(data), "bytes"); return u, data
        except Exception as e: print("  failed:", e)
    sys.exit("No FNDDS download worked")

N = {1008: "kcal", 1003: "p", 1005: "c", 1004: "f", 1079: "fib", 2000: "sug", 1093: "na"}
def r1(x): x = round(float(x or 0), 1); return int(x) if x == int(x) else x

def tidy(desc):
    d = re.sub(r"\s+", " ", desc).strip()
    return d

def main():
    if "--zip" in sys.argv: src, data = "local zip", open(sys.argv[sys.argv.index("--zip") + 1], "rb").read()
    else: src, data = find_zip()
    z = zipfile.ZipFile(io.BytesIO(data)); name = [n for n in z.namelist() if n.endswith(".json")][0]
    raw = json.loads(z.read(name)); foods = raw.get("SurveyFoods") or next(v for v in raw.values() if isinstance(v, list))
    cats, cat_ix, out = [], {}, []
    for fd in foods:
        nut = {}
        for n in fd.get("foodNutrients", []):
            nid = (n.get("nutrient") or {}).get("id")
            if nid in N and n.get("amount") is not None: nut[N[nid]] = n["amount"]
        if "kcal" not in nut: continue
        cat = ((fd.get("wweiaFoodCategory") or {}).get("wweiaFoodCategoryDescription") or "Other").strip()
        if cat not in cat_ix: cat_ix[cat] = len(cats); cats.append(cat)
        ports = []
        for p in sorted(fd.get("foodPortions", []), key=lambda p: p.get("sequenceNumber") or 99):
            desc, g = (p.get("portionDescription") or "").strip(), p.get("gramWeight")
            if not desc or not g or desc.lower().startswith("quantity not specified"): continue
            ports.append([re.sub(r"\s+", " ", desc), r1(g)])
        if not ports:   # only "Quantity not specified": keep its weight as a plain serving
            for p in fd.get("foodPortions", []):
                if p.get("gramWeight"): ports.append(["1 serving", r1(p["gramWeight"])]); break
        out.append([tidy(fd["description"]), cat_ix[cat], r1(nut.get("kcal")), r1(nut.get("p")), r1(nut.get("c")), r1(nut.get("f")),
                    r1(nut.get("fib")), r1(nut.get("sug")), round(float(nut.get("na") or 0)), ports[:6], fd.get("fdcId")])
    out.sort(key=lambda r: r[0].lower())
    pub = (raw.get("publicationDate") or re.search(r"(\d{4}-\d{2}-\d{2})", src or "") and re.search(r"(\d{4}-\d{2}-\d{2})", src).group(1) or "")
    doc = {"source": "USDA FoodData Central, FNDDS (Survey foods)", "license": "Public domain (CC0 1.0)", "url": "https://fdc.nal.usda.gov/",
           "release": pub, "built": datetime.date.today().isoformat(),
           "cols": ["name", "category", "kcal/100g", "protein g", "carbs g", "fat g", "fiber g", "sugars g", "sodium mg", "portions [label, grams]", "fdcId"],
           "cats": cats, "foods": out}
    s = json.dumps(doc, separators=(",", ":"), ensure_ascii=False)
    open(OUT, "w", encoding="utf-8").write(s)
    print(f"wrote {OUT}: {len(out)} foods, {len(cats)} categories, {len(s)//1024} KB, from {src}")

if __name__ == "__main__": main()
