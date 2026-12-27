"""Dataset preprocessing and exploratory data analysis page."""
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path
from data.preprocess import preprocess

def render():
    st.title("Campus Dataset: Preprocessing & EDA")
    st.caption("Facility records are an editable starter dataset. Confirm names and locations with your group before presenting them as official LGU data.")
    df=pd.read_csv(Path(__file__).resolve().parents[1]/"data"/"facilities.csv")
    c1,c2,c3=st.columns(3)
    c1.metric("Facility records",len(df)); c2.metric("Facility categories",df["category"].nunique()); c3.metric("Missing cells",int(df.isna().sum().sum()))
    st.subheader("Raw facility dataset"); st.dataframe(df,use_container_width=True,hide_index=True)
    if st.button("Run preprocessing",type="primary"):
        cleaned,report=preprocess(); st.session_state["cleaned_facilities"]=cleaned
        st.success("Preprocessing completed. Cleaned CSV and report saved in data/.")
        for line in report: st.write("• "+line)
    cleaned=st.session_state.get("cleaned_facilities")
    if cleaned is None:
        p=Path(__file__).resolve().parents[1]/"data"/"facilities_cleaned.csv"
        if p.exists(): cleaned=pd.read_csv(p)
    if cleaned is not None:
        st.subheader("Cleaned dataset"); st.dataframe(cleaned,use_container_width=True,hide_index=True)
        counts=cleaned.groupby("category",dropna=False).size().reset_index(name="facility_count")
        st.subheader("EDA: Facilities by category")
        fig=px.bar(counts,x="category",y="facility_count",text="facility_count",title="Number of facilities in each category")
        st.plotly_chart(fig,use_container_width=True)
        st.subheader("Category summary"); st.dataframe(counts,use_container_width=True,hide_index=True)
    st.info("Dataset note: this starter CSV has six records. Names are proposed labels from the project context; verify them. It does not claim surveyed GPS coordinates, official facility inventory, or measured walking distances.")
