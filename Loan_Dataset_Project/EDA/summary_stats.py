import pandas as pd
from EDA.dat_io import load_csv
from Utils.dir import *
from EDA.univariate import Categorical_Columns
from EDA.univariate import Numerical_Columns 

load_csv(INPUT_DIR / 'AQI_Data.csv')

'Shows Dataframe Shape'
def Dataframe_Shape(Dataframe):
    """
    Returns the Dataframe Shape for a Dataframe.
    
    Parameters:
    Dataframe: Pandas Dataframe called.
    """
    DS = Dataframe.shape
    return DS

'Shows Means of Numerical Columns'
def Dataframe_Mean(Dataframe):   
    """
    Shows the means of each Numerical column.
    
    Parameters:
    Dataframe: Pandas Dataframe called.
    """ 
    DM = Dataframe.mean()
    return DM

def Dataframe_Odds(Dataframe):
    """
    Shows the Odds of each Categorical column.
    
    Parameters:
    Dataframe: Pandas Dataframe called.
    """
    DO = []
    for f in Categorical_Columns(Dataframe):
        DO.append(Dataframe[f].value_counts(normalize=True)[0])
    CN = Categorical_Columns(Dataframe).columns 
    RF = dict(zip(CN, DO))
    return RF

'Shows Standard Deviations of Columns'
def Dataframe_SD(Dataframe):
    """
    Shows the Standard Deviation of each column.
    
    Parameters:
    Dataframe: Pandas Dataframe called.
    """
    DSD = Dataframe.std()
    return DSD

'Shows Minimum Values for Columns'
def Dataframe_Min(Dataframe):
    """
    Shows the Minimum Values of each column.
    
    Parameters:
    Dataframe: Pandas Dataframe called.
    """
    DM = Dataframe.min()
    return DM

"Shows Maximum Values for Columns"
def Dataframe_Max(Dataframe):
    """
    Shows the Maximum Values of each column.
    
    Parameters:
    Dataframe: Pandas Dataframe called.
    """
    DM = Dataframe.max()
    return DM

'Show Unique Counts for Columns'
def Unique_Count(Dataframe):
    """
    Show Unique Counts for Columns
    
    Parameters:
    Dataframe: Pandas Dataframe called.
    """
    UC = []
    for f in Dataframe:
        UC.append(len(set(Dataframe[f])))
    CN = Dataframe.columns
    UDC = dict(zip(CN, UC))
    return UDC

def Dataframe_Value_Count(Dataframe, Column, Value):
    """
    Counts the amount of a specific value in a Dataframe Column

    Parameters:
    Parameters:
    Dataframe: Pandas Dataframe called.
    Column: A Column in a Pandas Dataframe.
    Value: A specific row value to be checked.
    """
    count = (Dataframe[Column] == Value).sum()
    return count

'Shows percentage of Null Values for Columns'
def Null_Percent_Check(Dataframe):
    """
    Shows percentage of Null Values for Columns
    
    Parameters:
    Dataframe: Pandas Dataframe called.
    """
    NPC = Dataframe.isnull().sum()/(Dataframe.count()+1)
    return NPC

'Shows the Data Types for Columns'
def Type_Check(Dataframe):
    """
    Shows the Data Types for Columns
    
    Parameters:
    Dataframe: Pandas Dataframe called.
    """
    DF_Type_Check = Dataframe.dtypes
    return DF_Type_Check

