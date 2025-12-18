from pathlib import Path
import pandas as pd

RAW = Path("data/raw")
OUT = Path("data/processed")
OUT.mkdir(parents=True, exist_ok=True)

WSCUC_STATES = ["CA", "HI"]

sector_map = {
    1: "Public, 4-year",
    2: "Private nonprofit, 4-year",
    3: "Private for-profit, 4-year",
    4: "Public, 2-year",
    5: "Private nonprofit, 2-year",
    6: "Private for-profit, 2-year",
}
level_map = {1: "4-year", 2: "2-year"}

def read_csv(path: Path) -> pd.DataFrame:
    # IPEDS often needs latin1
    return pd.read_csv(path, encoding="latin1", low_memory=False)

if __name__ == "__main__":
    inst = read_csv(RAW / "hd2022.csv")

    # Basic fields we need
    inst = inst[inst["STABBR"].isin(WSCUC_STATES)][["UNITID", "INSTNM", "STABBR", "SECTOR", "ICLEVEL"]].copy()

    inst.rename(columns={
        "UNITID": "unitid",
        "INSTNM": "institution",
        "STABBR": "state",
        "SECTOR": "sector_code",
        "ICLEVEL": "level_code",
    }, inplace=True)

    inst["sector"] = inst["sector_code"].map(sector_map).fillna("Other/Unknown")
    inst["level"] = inst["level_code"].map(level_map).fillna("Other/Unknown")

    enr = read_csv(RAW / "ef2022a.csv")[["UNITID", "EFTOTLT"]].copy()
    enr.rename(columns={"UNITID": "unitid", "EFTOTLT": "enrollment_total"}, inplace=True)

    gr = read_csv(RAW / "gr2022.csv")[["UNITID", "GRTOTLT"]].copy()
    gr.rename(columns={"UNITID": "unitid", "GRTOTLT": "grad_rate_150"}, inplace=True)

    # Merge into one "analysis-ready" table (v1)
    df = (inst
          .merge(enr, on="unitid", how="left")
          .merge(gr, on="unitid", how="left"))

    # Remove duplicates (keep first occurrence per unitid)
    df = df.drop_duplicates(subset=["unitid"], keep="first")

    # Basic sanity cleaning
    df["enrollment_total"] = pd.to_numeric(df["enrollment_total"], errors="coerce")
    df["grad_rate_150"] = pd.to_numeric(df["grad_rate_150"], errors="coerce")

    # Clip grad rate to plausible range (leave NaN as NaN)
    df.loc[df["grad_rate_150"].notna(), "grad_rate_150"] = df["grad_rate_150"].clip(0, 100)

    # Save
    df.to_csv(OUT / "ipeds_wscuc_2022.csv", index=False)
    df.to_parquet(OUT / "ipeds_wscuc_2022.parquet", index=False)

    print("Saved:")
    print(" -", OUT / "ipeds_wscuc_2022.csv")
    print(" -", OUT / "ipeds_wscuc_2022.parquet")
    print("\nRows:", len(df))
    print(df.head(3))
