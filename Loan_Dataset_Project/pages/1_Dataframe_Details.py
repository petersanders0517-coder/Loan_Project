import os
from Utils.dataframe_details import *
from main import DF_cleaned
from EDA.dat_io import *
from EDA.bivariate import *
from EDA.cleaning_tools import *
from EDA.missingness import *
from EDA.multicollinearity import *
from EDA.outliers import *
from EDA.summary_stats import *
from EDA.target_analysis import *
from EDA.univariate import *
from EDA.validator import *
from EDA.visualizations import *
from Utils.scalar import Data_Scalar
import streamlit as st
import io

df = DF_cleaned
st.set_page_config(layout='wide')

Dataframe_Details_Page(df)