"""Dataset cleaning: trims text, removes exact duplicate IDs/names, reports missing fields."""
from pathlib import Path
import pandas as pd
BASE=Path(__file__).resolve().parent
SOURCE=BASE/"facilities.csv"
OUTPUT=BASE/"facilities_cleaned.csv"
REPORT=BASE/"preprocessing_report.txt"
def preprocess():
    df=pd.read_csv(SOURCE)
    before=len(df)
    for col in df.select_dtypes(include="object").columns: df[col]=df[col].fillna("").astype(str).str.strip()
    missing_before=int(df.isna().sum().sum())
    df=df.drop_duplicates(subset=["facility_id"])
    df=df.drop_duplicates(subset=["name"])
    df=df[df["name"]!=""]
    df.to_csv(OUTPUT,index=False,encoding="utf-8-sig")
    report=[f"Rows before cleaning: {before}",f"Rows after cleaning: {len(df)}",f"Duplicate/invalid rows removed: {before-len(df)}",f"Missing values before cleaning: {missing_before}","Text fields: trimmed; missing text replaced with empty strings."]
    REPORT.write_text("\n".join(report),encoding="utf-8")
    return df,report
if __name__=="__main__":
    _,r=preprocess();print("\n".join(r))
