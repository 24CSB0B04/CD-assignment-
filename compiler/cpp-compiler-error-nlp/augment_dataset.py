import pandas as pd
import random

df = pd.read_csv("data/nlp_pairs.csv")

augmented_rows = []

for _, row in df.iterrows():
    input_text = row["input"]
    target_text = row["target"]

    # Variation 1: Add prefix
    augmented_rows.append({
        "input": "Compiler error: " + input_text,
        "target": target_text
    })

    # Variation 2: Rephrase target slightly
    augmented_rows.append({
        "input": input_text,
        "target": "This error occurs because " + target_text
    })

# Combine original + augmented
aug_df = pd.concat([df, pd.DataFrame(augmented_rows)], ignore_index=True)

aug_df.to_csv("data/nlp_pairs_augmented.csv", index=False)

print("Augmented dataset size:", len(aug_df))