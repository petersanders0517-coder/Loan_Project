import os
from Utils.dataframe_target import *
from main import DF_cleaned

df = DF_cleaned

st.set_page_config(layout='wide')

Dataframe_Target_Page(df, 'loan_status')
