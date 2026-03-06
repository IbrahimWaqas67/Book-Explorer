import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import streamlit as st
Chall=pd.read_csv ("data.csv")
Chall=Chall.dropna ()
Chall=Chall.drop_duplicates ()
st.title ("A dashboard showing the books dataset uncovering how reading trends have evolved Overtime")
st.dataframe (Chall)
Column1,Column2=st.columns(2)
with Column1:
    plt.figure ()
    plt.scatter (Chall["average_rating"],Chall["num_pages"])
    plt.xlabel("Average Ratings")
    plt.ylabel ("Number of Pages")
    st.pyplot(plt)
Slashy=Chall["categories"].value_counts ().head (5)
with Column2:
    plt.figure ()
    plt.pie (Slashy,labels=Slashy.index,autopct="%1.1f%%")
    st.pyplot(plt)