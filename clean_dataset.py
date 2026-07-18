import pandas as pd
import re

df = pd.read_csv("combined_hate_speech_dataset.csv")

# keep only cols we actually need
df = df[["text", "hate_label"]].dropna()

# basic clean: remove urls, extra quotes, extra whitespace
def clean_text(t):
    t = re.sub(r"http\S+|pic\.twitter\.com\S+", "", str(t))  # strip links
    t = t.replace('"', "").strip()
    t = re.sub(r"\s+", " ", t)  # collapse multi-spaces
    return t

df["text"] = df["text"].apply(clean_text)
df = df[df["text"].str.len() > 3]  # drop near-empty rows
df["hate_label"] = df["hate_label"].astype(int)
df = df.drop_duplicates(subset="text")

df.to_csv("combined_hate_speech_dataset_clean.csv", index=False)
print(f"cleaned rows: {len(df)}")
