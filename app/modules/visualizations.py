import streamlit as st
import pandas as pd

class Ploty:

    def __init__(self,data):
        pass

    def scatter(self,data:pd.DataFrame):
        return st.scatter_chart(data)
    def bar(self,data:pd.DataFrame):
        return st.bar_chart(data)
    def hist(self,data:pd.DataFrame):
        return st.line_chart(data)
    def multi_scatter(self):
        pass
    def multi_bar(self):
        pass
    def multi_hist(self):
        pass