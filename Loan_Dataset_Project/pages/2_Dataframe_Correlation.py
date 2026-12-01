import os
from Utils.dataframe_correlation import *
from main import DF_cleaned

df = DF_cleaned

st.set_page_config(layout='wide')

Dataframe_Correlation_Page(df, False, .7)
