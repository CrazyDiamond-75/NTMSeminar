import yaml, json, re

from arxivql.taxonomy import categories_by_id

all_possible_titles = {v.name for _, v in categories_by_id.items()}

with open("config.yml", "r") as f:
    config = yaml.safe_load(f)

# seen = set()
# seen_r = set()

hits = 0
totals = 0
errors = 0

# Open corrected results and build rows if needed
# rows = []
with open(config["correction"]["output"], "r", encoding="utf-8") as f:
    for l in f:
        totals += 1

        line = json.loads(l)
        line["responses"] = re.search(r"\[1\]\s*(.*?):", line["responses"]).group(1)
        # rows.append(line)

        if line["responses"] == line["label"]:
            hits += 1

        if line["responses"] not in all_possible_titles:
            errors += 1

print(f"Accuracy: {hits}/{totals} = {float(hits) / float(totals)}")
print(f"Matching errors: {errors}")
