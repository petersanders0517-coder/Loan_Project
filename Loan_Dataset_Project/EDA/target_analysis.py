import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from EDA.univariate import Skewness_Categorical, Skewness_Numerical
from EDA.univariate import Hist_Plot, Bar_Plot
from EDA.outliers import Detect_Outliers_IQR


def Target_Skewness_Numerical(Dataframe, Target):
    """
    Calls Skewness of Target Numerical Feature
    
    Parameters:
    Dataframe: Pandas Dataframe called.
    Target: Column Variable called from Dataframe.
    """
    ST = Skewness_Numerical(Dataframe)[Target]
    return ST

def Target_Skewness_Categorical(Dataframe, Target):
    """
    Calls Skewness of Target Categorical Feature
    
    Parameters:
    Dataframe: Pandas Dataframe called.
    """
    SC = Skewness_Categorical(Dataframe)[Target]
    return SC

"Calls % of 0s in Target Variable"
def Zero_Perc_Target(Dataframe, Target):
    """
    Calls % of 0s in Target Variable
    
    Parameters:
    Dataframe: Pandas Dataframe called.
    Target: Column Variable called from Dataframe.
    """
    ZC = ((Dataframe[Target] == 0).sum())/(Dataframe[Target]).count()
    return ZC

"Calls a distribution chart for Target in Dataframe"
def Target_Distribution(Dataframe, Target):
    """
    Calls a distribution chart for Target in Dataframe
    
    Parameters:
    Dataframe: Pandas Dataframe called.
    Target: Column Variable called from Dataframe.
    """
    if pd.api.types.is_numeric_dtype(Dataframe[Target]):
        Hist_Plot(Dataframe, Target)
    elif pd.api.types.is_categorical_dtype(Dataframe[Target]):
        Bar_Plot(Dataframe, Target)

"Returns Outliers for target in Dataframe"
def Target_Outliers(Dataframe, Target):
    """
    Returns Outliers for target in Dataframe
    
    Parameters:
    Dataframe: Pandas Dataframe called.
    Target: Column Variable called from Dataframe.
    """
    DO = Detect_Outliers_IQR(Dataframe, Target)
    return DO
