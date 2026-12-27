import pandas as pd

df = pd.read_csv("sih26106-email-forensics-main/sih26106-email-forensics-main/dataset/starter_phishing_dataset.csv")

print("Dataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nFirst 5 Emails:")
print(df.head())

print("\nLabel Distribution:")
print(df["label"].value_counts())