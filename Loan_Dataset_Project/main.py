import os
import sys
from pathlib import Path
import io
import streamlit as st

os.chdir(Path(__file__).parent)

from Utils.dir import *

#config Path 
config_path = BASEPATH / 'config' / 'config.yaml'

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
from sklearn.model_selection import train_test_split, cross_val_score
import statsmodels.api as sm
import statsmodels.formula.api as smf
from sklearn.preprocessing import MinMaxScaler
from Utils.scalar import *
from Scripts.training_data import *
from Scripts.training import *
from sklearn.preprocessing import LabelEncoder, OneHotEncoder
from sklearn.metrics import confusion_matrix, classification_report, precision_score, recall_score, ConfusionMatrixDisplay
from sklearn.metrics import roc_auc_score
from sklearn import tree
from sklearn.ensemble import RandomForestClassifier
import xgboost as xgb
import streamlit as st

DF_cleaned = load_csv(INPUT_DIR/'loan_data.csv')

DF_cleaned = load_csv(INPUT_DIR/'loan_data.csv')
DF_cleaned = Object_to_Dummies(DF_cleaned, 'person_gender')
DF_cleaned = Object_to_Dummies(DF_cleaned, 'person_home_ownership')
DF_cleaned = Object_to_Dummies(DF_cleaned, 'loan_intent')
DF_cleaned = Object_to_Dummies(DF_cleaned, 'previous_loan_defaults_on_file')
DF_cleaned = Object_to_Label_Encoding(DF_cleaned, 'person_education')
DF_cleaned = Dataframe_Column_Change_Type(DF_cleaned, 'loan_status', 'category')

DF_cleaned = DF_cleaned

st.write('## Initializes Code. Please utilize sidebar to access Dataframe Modeling and Information')

