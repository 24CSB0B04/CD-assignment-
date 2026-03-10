import pandas as pd
import os
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics.pairwise import cosine_similarity

# ===============================
# Load Dataset
# ===============================

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
CSV_PATH = os.path.join(BASE_DIR, "data", "compiler_errors", "labeled_errors.csv")

df = pd.read_csv(CSV_PATH)

# Clean whitespace
df["error_type"] = df["error_type"].str.strip()
df["error_message"] = df["error_message"].str.strip()

X = df["error_message"]
y = df["error_type"]

# ===============================
# Train ML Model
# ===============================

vectorizer = TfidfVectorizer(lowercase=True, ngram_range=(1, 2))
X_vec = vectorizer.fit_transform(X)

clf = LogisticRegression(max_iter=1000)
clf.fit(X_vec, y)

print("✅ ML model trained successfully")


# ===============================
# Enhanced Hybrid Explanation
# ===============================

def explain_error_ml(error_msg: str):

    error_msg = error_msg.lower().strip()

    # ==================================================
    # 1️⃣ High-Confidence Deterministic Pattern Rules
    # ==================================================

    # Missing semicolon pattern
    if "expected ',' or ';'" in error_msg or "expected ';'" in error_msg:
        row = df[df["error_message"].str.contains("Missing semicolon", case=False, na=False)].iloc[0]

        explanation = row["explanation"]
        explanation += "\n\nThe compiler encountered the next token and assumed the previous statement was incomplete."
        fix = row["fix_suggestion"]

        return {
            "type": "Syntax Error",
            "meaning": explanation.strip(),
            "fix": fix.strip()
        }

    # Missing closing brace
    if "expected '}'" in error_msg:
        row = df[df["error_message"].str.contains("Expected closing brace", case=False, na=False)].iloc[0]

        return {
            "type": "Syntax Error",
            "meaning": row["explanation"],
            "fix": row["fix_suggestion"]
        }

    # Missing closing parenthesis
    if "expected ')'" in error_msg:
        row = df[df["error_message"].str.contains("Missing closing parenthesis", case=False, na=False)].iloc[0]

        return {
            "type": "Syntax Error",
            "meaning": row["explanation"],
            "fix": row["fix_suggestion"]
        }

    # ==================================================
    # 2️⃣ ML Classification (Fallback)
    # ==================================================

    input_vec = vectorizer.transform([error_msg])
    predicted_type = clf.predict(input_vec)[0]

    subset = df[df["error_type"] == predicted_type]

    subset_vec = vectorizer.transform(subset["error_message"])
    similarities = cosine_similarity(input_vec, subset_vec)

    best_idx = similarities.argmax()
    best_row = subset.iloc[best_idx]

    explanation = best_row["explanation"]
    fix = best_row["fix_suggestion"]

    # ==================================================
    # 3️⃣ Dynamic Token Injection
    # ==================================================

    token_match = re.findall(r"'(.*?)'", error_msg)

    if token_match:
        token = token_match[0]
        explanation += f"\n\nThe issue appears near '{token}'."
        fix += f" Carefully check the usage of '{token}'."

    # ==================================================
    # 4️⃣ Smart Context Hints
    # ==================================================

    if ";" in error_msg:
        explanation += "\n\nReminder: Every C++ statement must end with a semicolon (;)."

    if "{" in error_msg or "}" in error_msg:
        explanation += "\n\nBlocks such as functions, loops, and conditions must have matching braces."

    if "(" in error_msg or ")" in error_msg:
        explanation += "\n\nEnsure that every opening parenthesis '(' has a matching closing parenthesis ')'."

    # ==================================================
    # Final Output
    # ==================================================

    return {
        "type": predicted_type,
        "meaning": explanation.strip(),
        "fix": fix.strip()
    }