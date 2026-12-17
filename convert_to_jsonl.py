#!/usr/bin/env python

import csv, json, sys, re

# Used to convert the arxiv topic labels to human language
from arxivql.taxonomy import categories_by_id

# IMPORTANT: I REMOVED LINE 11293 OF THE ORIGINAL DATASET AS IT ONLY CONTAINS AN ERROR RELATED TO THE DATA COLLECTION.

INPUT = sys.argv[1]
OUTPT = INPUT[: len(INPUT) - 4] + "_train.jsonl"
OUTPT_T = INPUT[: len(INPUT) - 4] + "_test.jsonl"
OUTPT_V = INPUT[: len(INPUT) - 4] + "_vali.jsonl"

# Default value for sampled training set.
TRAIN_PERCENTAGE = 100

# Default value for sampled validation set.
V_PERCENTAGE = 50

if not INPUT:
    sys.exit(1)

new_cols = {"title": "id", "abstract": "text", "category": "label"}

# new_labels = lambda txt: re.sub(r"[^\w\s]", "_", txt)  # Converts periods to underscores.

# Load once to get entry counts
with open(INPUT, newline="", encoding="utf-8") as csvfile:
    rows = list(csv.DictReader(csvfile))

N = len(rows)
should_be_sampled_t = set(range(N)[:: 100 // TRAIN_PERCENTAGE])
should_be_sampled_v = set(
    range(N)[
        :: 100
        // (int(100 * ((float(V_PERCENTAGE) / 100) * (float(TRAIN_PERCENTAGE) / 100))))
    ]
)

seen = set()

with open(INPUT, newline="", encoding="utf-8") as csvfile:
    reader = csv.DictReader(csvfile)

    with open(OUTPT, "w", encoding="utf-8") as jsonfile:
        with open(OUTPT_T, "w", encoding="utf-8") as jsonfile_t:
            with open(OUTPT_V, "w", encoding="utf-8") as jsonfile_v:

                for i, row in enumerate(reader):
                    # Renames to expected column labels.
                    row = {new_cols[key]: value for key, value in row.items()}

                    # Adds the title to the text.
                    row["text"] = row["id"] + ": " + row["text"]

                    # Cleans up the labels for topicGPT.
                    lookup = categories_by_id[row["label"]]
                    row["label"] = lookup.name

                    # Add a line to the output `topic_output` file.
                    if row["label"] not in seen:
                        print(f"[1] {lookup.name} (Count: 1): {lookup.description}")
                        seen.add(row["label"])

                    # Checks if the row should only be part of the testing dataset
                    if row["id"][0] in ["t", "T"]:
                        jsonfile_t.write(json.dumps(row, ensure_ascii=False) + "\n")
                    else:
                        if i in should_be_sampled_t:
                            jsonfile.write(json.dumps(row, ensure_ascii=False) + "\n")
                        if i in should_be_sampled_v:
                            jsonfile_v.write(json.dumps(row, ensure_ascii=False) + "\n")
