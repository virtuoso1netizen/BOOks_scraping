import streamlit as st
import pandas as pd
import sqlite3

conn = sqlite3.connect("books.db")
df = pd.read_sql("SELECT * FROM books", conn)

st.title("Book Pricing Dashboard")

st.metric("Total Books", len(df))
st.metric("Average Price", round(df["price"].mean(),2))

search = st.text_input("Search Book")

if search:
    df = df[df["title"].str.contains(search, case=False)]

st.dataframe(df)

st.subheader("Top 10 Cheapest Books")
st.dataframe(df.nsmallest(10, "price"))
