import streamlit as st, pandas as pd, numpy as np
import matplotlib.pyplot as plt
from statistics_toolkit import summarize
st.set_page_config(page_title="Statistics Toolkit", page_icon="📊", layout="wide")
from ui_theme import apply_theme
apply_theme()
st.title("Statistics Toolkit")
st.caption("Turn a numeric dataset into a clear statistical summary.")
mode = st.radio("Data input", ["Enter values","Upload CSV"], horizontal=True)
values = []
if mode=="Enter values":
    raw = st.text_area("Numbers separated by commas", "12, 15, 18, 18, 21, 24, 27, 30")
    try: values = [float(x.strip()) for x in raw.split(",") if x.strip()]
    except ValueError: st.error("Use numeric values separated by commas.")
else:
    file = st.file_uploader("Upload a CSV file", type="csv")
    if file:
        df = pd.read_csv(file); col = st.selectbox("Select numeric column", df.select_dtypes("number").columns)
        values = df[col].dropna().tolist()
if values:
    try:
        r=summarize(values)
        cols=st.columns(4)
        for c,(label,key) in zip(cols,[("Count","count"),("Mean","mean"),("Median","median"),("Std. deviation","population_std_dev")]): c.metric(label, f"{r[key]:,.3f}" if key!="count" else r[key])
        st.subheader("Detailed summary")
        st.dataframe(pd.DataFrame({"Metric":["Minimum","Maximum","Range","Mode","Population variance"],"Value":[r["minimum"],r["maximum"],r["range"],", ".join(map(str,r["mode"])) or "No mode",r["population_variance"]]}),hide_index=True,use_container_width=True)
        fig,ax=plt.subplots(); ax.hist(values,bins="auto",edgecolor="white"); ax.set(title="Value distribution",xlabel="Value",ylabel="Frequency"); st.pyplot(fig)
    except Exception as e: st.error(str(e))
else: st.info("Enter data or upload a CSV to generate the analysis.")
