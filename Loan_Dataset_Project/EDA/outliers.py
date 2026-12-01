from EDA.dat_io import *
from EDA.univariate import Numerical_Columns
import pandas as pd
import numpy as np
from scipy import stats

'Calculates Inter Quartile Ranges for columns'
def IQR_Values(Dataframe):
    """
    Calculates and Returns Interquartile Ranges for Columns in Dataframe.
    
    Parameters:
    Dataframe: Pandas Dataframe called.
    """
    IQR_Values = []
    Keys = []
    for f in Dataframe:
        IQR_Values.append(stats.iqr(Dataframe[f]))
        Keys.append(f)
    IQR_D = dict(zip(Keys, IQR_Values))
    return IQR_D

'Calculate Z-Score for Columns in a Dataframe'
def Z_Score(Dataframe):
    """
    Calculates the Z-Score for Columns in a Dataframe.
    
    Parameters:
    Dataframe: Pandas Dataframe called.
    """
    ZS = []
    for d in Dataframe:
        ZS.append(stats.zscore(Dataframe))
    ZS = ZS[0]
    return ZS

'Detects Outliers for a column in a Datframe'
def Detect_Outliers_IQR(Dataframe, Column):
    """
    Calculates and Detects Outliers a given Column in a Dataframe.
    
    Parameters:
    Dataframe: Pandas Dataframe called.
    Column: A Column in a Pandas Dataframe.
    """
    Q1 = Dataframe[Column].quantile(.25)
    Q3 = Dataframe[Column].quantile(.75)
    IQR = Q3 - Q1
        
    lower_bound = Q1 - 1.5*IQR
    Upper_Bound = Q3 + 1.5*IQR

    return Dataframe[(Dataframe[Column] < lower_bound) | (Dataframe[Column] > Upper_Bound)]

"Calculates Number of Outliers for Each Column in a Dataframe"
def Outlier_Summary(Dataframe):
    """
    Calculates the number of Outleirs for Each Column in a Dataframe.
    
    Parameters:
    Dataframe: Pandas Dataframe called.
    """
    Keys = []
    SDO = []
    for f in Numerical_Columns(Dataframe):
        SDO.append(len(Detect_Outliers_IQR(Numerical_Columns(Dataframe), f)))
        Keys.append(f)
    SDO_D = dict(zip(Keys, SDO))
    return SDO_D