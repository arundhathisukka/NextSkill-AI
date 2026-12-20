
from utils.sidebar import render_sidebar

render_sidebar()
import streamlit as st
import sqlite3
from pathlib import Path
import pandas as pd

st.title("👤 My Saved Profiles")

DB_PATH = Path(__file__).resolve().parent.parent / "data" / "nextskill.db"

conn = sqlite3.connect(DB_PATH)

df = pd.read_sql_query("SELECT * FROM profiles", conn)

conn.close()

if not df.empty:
    st.success("Saved profiles found!")
    st.dataframe(df, use_container_width=True)
else:
    st.info("No profiles saved yet.")
