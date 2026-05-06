import streamlit as st
import pandas as pd

st.title('COVID Vaccine ML Dashboard')

metrics = pd.read_csv('reports/metrics.csv')
st.dataframe(metrics)
