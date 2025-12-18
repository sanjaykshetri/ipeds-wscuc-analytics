import pandas as pd

df = pd.read_parquet("data/processed/ipeds_wscuc_2022.parquet")
print(df.shape)
print("\nState distribution:")
print(df["state"].value_counts(dropna=False))
print("\nLevel distribution:")
print(df["level"].value_counts(dropna=False))
print("\nEnrollment and Grad Rate statistics:")
print(df[["enrollment_total", "grad_rate_150"]].describe())
print("\nMissing grad rate:", f"{df['grad_rate_150'].isna().mean():.1%}")
