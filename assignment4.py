"""
UCS420: Cognitive Computing
Assignment 4 - A Cognitive FAQ System Using Pandas (Nova 2.0)


import re
import pandas as pd

ROLL_NUMBER = "1024170022"      

pd.set_option("display.max_colwidth", None)
pd.set_option("display.width", 250)
pd.set_option("display.max_columns", None)

# ---------------------------------------------------------------------
# Q1: Build the personalised knowledge base (exactly 6 FAQ entries)
# ---------------------------------------------------------------------
print("=" * 70)
print("Q1: Knowledge base")
print("=" * 70)

fixed_entries = [
    {"question": "what is the annual fee", "answer": "The annual fee is Rs 500.",
     "keywords": "fee cost price charge", "category": "billing"},
    {"question": "how to reset password", "answer": "Go to Settings > Reset Password.",
     "keywords": "password reset login", "category": "account"},
    {"question": "what are your working hours", "answer": "We are open 9 AM to 5 PM.",
     "keywords": "hours timing open time", "category": "general"},
    {"question": "how can i pay the fee",
     "answer": "You can pay via UPI, card, or net banking.",
     "keywords": "pay payment upi fee", "category": "billing"},
]

# Pool of realistic entries for each category (one is picked per digit)
entry_pool = {
    "billing": [
        {"question": "how do i get a refund",
         "answer": "Refunds are processed within 7 working days to your original payment method.",
         "keywords": "refund return cancel money"},
        {"question": "where can i download my invoice",
         "answer": "Go to Billing > Invoices and click Download.",
         "keywords": "invoice receipt download bill"},
        {"question": "what happens if my transaction fails",
         "answer": "If money is deducted, it is automatically reversed within 5 working days.",
         "keywords": "failed transaction declined reversed"},
    ],
    "account": [
        {"question": "how do i update my registered mobile number",
         "answer": "Go to Profile > Contact Details, enter the new number and verify it with an OTP.",
         "keywords": "mobile number phone update"},
        {"question": "how do i delete my account",
         "answer": "Go to Settings > Privacy > Delete Account and confirm with your password.",
         "keywords": "delete close remove account"},
        {"question": "how do i change my email address",
         "answer": "Go to Profile > Email, enter the new address and click the verification link.",
         "keywords": "email change address verify"},
    ],
    "general": [
        {"question": "where is your office located",
         "answer": "Our main office is on the 2nd floor of the Main Campus Building.",
         "keywords": "office location address visit"},
        {"question": "how can i contact support",
         "answer": "Email support@example.com or call 1800-000-000 during working hours.",
         "keywords": "contact support help email"},
        {"question": "do you work on public holidays",
         "answer": "No, we are closed on all public holidays.",
         "keywords": "holiday closed public off"},
    ],
}

categories = ["billing", "account", "general"]
last_two_digits = [int(ch) for ch in ROLL_NUMBER if ch.isdigit()][-2:]
print("Roll number:", ROLL_NUMBER, "-> last two digits:", last_two_digits)

personalised_entries = []
used_count = {"billing": 0, "account": 0, "general": 0}

for d in last_two_digits:
    category = categories[d % 3]
    print("digit {} -> categories[{} % 3] = {}".format(d, d, category))
    entry = dict(entry_pool[category][used_count[category]])   # copy
    used_count[category] += 1                                  # avoid duplicates
    entry["category"] = category
    personalised_entries.append(entry)

df = pd.DataFrame(fixed_entries + personalised_entries)
print("\nFinal 6-row DataFrame:")
print(df)


# ---------------------------------------------------------------------
# Q2: Generate and score a hypothesis
# Score per query word: 2 if it is in the entry's keywords,
#                       1 if it is only in the question, else 0.
# Confidence = total score / maximum possible score (2 x number of words).
# ---------------------------------------------------------------------
print("\n" + "=" * 70)
print("Q2: Scoring function")
print("=" * 70)

STOPWORDS = {"what", "is", "the", "are", "how", "do", "i", "my", "to", "can",
             "a", "an", "of", "your", "you", "for", "in", "on", "and", "or",
             "does", "if", "me", "we", "it"}


def tokenize(text):
    """Lowercase the text and split it into words."""
    return re.findall(r"[a-z0-9]+", text.lower())


def score_query(query, data):
    """Return all matching entries ranked by confidence (highest first)."""
    words = [w for w in tokenize(query) if w not in STOPWORDS]
    columns = ["question", "answer", "category", "score", "confidence"]
    if not words:
        return pd.DataFrame(columns=columns)

    results = []
    for _, row in data.iterrows():
        keyword_set = set(row["keywords"].split())
        question_set = set(tokenize(row["question"]))

        score = 0
        for w in words:
            if w in keyword_set:
                score += 2
            elif w in question_set:
                score += 1

        if score > 0:
            results.append({
                "question": row["question"],
                "answer": row["answer"],
                "category": row["category"],
                "score": score,
                "confidence": round(score / (2 * len(words)), 2),
            })

    ranked = pd.DataFrame(results, columns=columns)
    return ranked.sort_values("score", ascending=False,
                              kind="stable").reset_index(drop=True)


for q in ["how do i reset my password", "annual fee payment"]:
    print("\nQuery:", q)
    print(score_query(q, df))


# ---------------------------------------------------------------------
# Q3: Return all questions belonging to a given category
# ---------------------------------------------------------------------
print("\n" + "=" * 70)
print("Q3: Same category")
print("=" * 70)


def same_category(category_name, data):
    """Return all questions that belong to the given category."""
    return data[data["category"] == category_name]["question"].tolist()


# Use the category of the first personalised entry
chosen_category = personalised_entries[0]["category"]
print("Questions in category '{}':".format(chosen_category))
for question in same_category(chosen_category, df):
    print(" -", question)


# ---------------------------------------------------------------------
# Q4: Add a new keyword to one entry and save the DataFrame to CSV
# ---------------------------------------------------------------------
print("\n" + "=" * 70)
print("Q4: Add a keyword and save to CSV")
print("=" * 70)

entry_index = 0     # the entry "what is the annual fee"
print("Selected entry:", df.at[entry_index, "question"])
print("Current keywords:", df.at[entry_index, "keywords"])

new_keyword = input("Enter a new keyword to add: ").strip().lower()
if new_keyword and new_keyword not in df.at[entry_index, "keywords"].split():
    df.at[entry_index, "keywords"] += " " + new_keyword
    print("Updated keywords:", df.at[entry_index, "keywords"])
else:
    print("Keyword empty or already present. No change made.")

csv_name = "{}_faq_data.csv".format(ROLL_NUMBER)
df.to_csv(csv_name, index=False)
print("Saved to", csv_name)


# ---------------------------------------------------------------------
# Q5: Number of FAQ entries per category (using groupby)
# ---------------------------------------------------------------------
print("\n" + "=" * 70)
print("Q5: Entries per category")
print("=" * 70)

print(df.groupby("category").size())


# ---------------------------------------------------------------------
# Q6: Handle ties - print ALL entries that share the highest score
# ---------------------------------------------------------------------
print("\n" + "=" * 70)
print("Q6: Tie handling")
print("=" * 70)


def best_matches(query, data):
    """Print the best match; if several tie for the top score, print all."""
    ranked = score_query(query, data)
    if ranked.empty:
        print("No matching entry found.")
        return ranked

    top_score = ranked["score"].max()
    best = ranked[ranked["score"] == top_score]

    if len(best) > 1:
        print("Tie! {} entries are equally good matches (confidence {}):"
              .format(len(best), best["confidence"].iloc[0]))
    else:
        print("Single best match (confidence {}):"
              .format(best["confidence"].iloc[0]))

    print(best[["question", "answer", "category"]].to_string(index=False))
    return best


print("\nQuery with a tie: 'fee'")
best_matches("fee", df)

print("\nQuery without a tie: 'how do i reset my password'")
best_matches("how do i reset my password", df)
