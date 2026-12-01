import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LogisticRegression 
from EDA.univariate import Numerical_Columns, Categorical_Columns
from EDA.cleaning_tools import *
from EDA.multicollinearity import Correlation_Matrix

"Returns Table of Select Feature and Target"
def Feature_vs_Target(Dataframe, Feature_1, Feature_2):
    """
    Initializes the function which returns a table with only the select feature and select target.

    Parameters:
    Dataframe: The Dataframe the feature and target are called from.
    Feature_1: A column in the called Dataframe.
    Feature_2: Another Column in the called Dataframe.
    """
    FVT = Dataframe[[Feature_1, Feature_2]]
    return FVT
    

"Returns Table of Numerical Features and Target"
def Numerical_vs_Target(Dataframe, Target):
    """
    Returns a table of all numerical features and the target in a Dataframe.

    Parameters:
    Dataframe: The Dataframe the Target is called from.
    Target: Target from Dataframe.

    Note.
    Target does not need to be numerical, if duplicate duplicate will be erased.
    """
    NVT = pd.merge(Numerical_Columns(Dataframe), pd.DataFrame(Dataframe[Target]), left_index=True, right_index=True).T.drop_duplicates().T
    str_Target = '{}'.format(Dataframe[Target].name).split('=')[0]
    NVT.columns = [*NVT.columns[:-1], f'{str_Target}']
    return NVT

"Returns table of Categorical Features and Target"
def Categorical_vs_Target(Dataframe, Target):
    """
    Returns a table of all Categorical features and the target in a Dataframe.

    Parameters:
    Dataframe: The Dataframe the Target is called from.
    Target: Target from Dataframe.

    Note.
    Target does not need to be Categorical, if duplicate duplicate will be erased.
    """
    CVT = pd.merge(Categorical_Columns(Dataframe), pd.DataFrame(Dataframe[Target]), left_index=True, right_index=True).T.drop_duplicates().T
    str_Target = '{}'.format(Dataframe[Target].name).split('=')[0]
    CVT.columns = [*CVT.columns[:-1], f'{str_Target}']
    return CVT

"Returns Table of a given's columns correlation with other features in Dataframe"
def Correlation_Column(Dataframe, Target):
    """
    Returns a table Target and all correlation values with other features in Dataframe.\
    
    Parameters:
    Dataframe: The Dataframe the target is called from.
    Target: Target Column from Dataframe
    """
    cm = Correlation_Matrix(Dataframe)
    CC = cm[Target]
    return CC
    
"Returns Table of Feature Importanct of Column"
def Feature_Importance(Dataframe, Target):
    """
    Returns table of Feature Importance for all features in a Dataframe on Targets values.

    Parameters:
    Dataframe: The Dataframe that contains all feature to compare against the target. 
    Target: The target Dataframe that contains the feature of interest.

    Note.
    Target does not need to be in dataframe but it must be in dataframe format and have the same number of rows as the Dataframe.
    """
    model = LogisticRegression().fit(Dataframe, Target)
    importance = model.coef_[0]
    importance = importance.tolist()
    LR = List_To_Range(importance)
    for f, s in enumerate(importance):
        print(f"Feature {f}, Score: {s}")
    plt.bar(Dataframe.columns, importance)
    plt.xticks(rotation=85)
    plt.axhline(y=0, color='#000000', linewidth=1)
    plt.show()
    
    