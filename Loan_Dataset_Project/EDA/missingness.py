from EDA.dat_io import *
import numpy as np
import pandas as pd

'summary of missing'
def Missing_Summary(Dataframe):
    """
    Returns a summary of amount of missing rows in a dataset for each column

    Parameters:
    Dataframe: A pandas Dataframe.
    """
    MS = Dataframe.info()
    return MS

'Number of Missing Rows for Columns'
def Missing_Rows(Dataframe):
    """
    Returns the number of missing rows for each column in a Dataframe

    Parameters:
    Dataframe: A pandas Dataframe.
    """
    MR = Dataframe.isnull().sum()
    return MR

'Detects Which Rows have missing Data in a Dataframe'
def Detect_Missing_Rows(Dataframe):
    """
    Returns the missing rows for columns in a Dataframe

    Parameters:
    Dataframe: A pandas Dataframe
    """
    DMR = Dataframe[Dataframe.isnull().any(axis=1)]
    return DMR