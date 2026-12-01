import pandas as pd
import numpy as np
import statsmodels.api as sm
from sklearn.model_selection import train_test_split, cross_val_score
from EDA.cleaning_tools import *

def Dataframe_Model_Prep_Interpretation(Dataframe, Target, size=.2, Droplist=None):
    """
    Splits Data into X: Dataframe and y:Target;
    Adds constant 
    Splits the model into training and test data.
    default split is .2; 20% of data is reserved for testing.
    return order is X_train, X_test, y_train, y_test so define your variables as such.
    
    Parameters:
    Dataframe: The Pandas Dataframe being used.
    Target: Column Variable called from Dataframe.
    size: Determines the size of data held back for test model, higher size means a higher proportion of reserved data.
    Droplist: List of columns to be dropped.
    """
    if Droplist == None:
        X, y = Split_Target(Dataframe, Target)
        X = sm.add_constant(X)
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=size, random_state=42)
        return X_train, X_test, y_train, y_test
    if Droplist != None:
        X, y = Split_Target(Dataframe, Target)
        X = sm.add_constant(X)
        X = Dataframe_drop(X, Droplist)
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=size, random_state=42)
        return X_train, X_test, y_train, y_test

def Dataframe_Model_Prep_Classification(Dataframe, Target, size=.2, Droplist=None):
    """
    Splits Data into X: Dataframe and y:Target;
    Adds constant 
    Splits the model into training and test data.
    default split is .2; 20% of data is reserved for testing.
    return order is X_train, X_test, y_train, y_test so define your variables as such.
    
    Parameters:
    Dataframe: The Pandas Dataframe being used.
    Target: Column Variable called from Dataframe.
    size: Determines the size of data held back for test model, higher size means a higher proportion of reserved data.
    Droplist: List of columns to be dropped.
    """
    if Droplist == None:
        X, y = Split_Target(Dataframe, Target)
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=size, random_state=42)
        return X_train, X_test, y_train, y_test
    if Droplist != None:
        X, y = Split_Target(Dataframe, Target)
        X = Dataframe_drop(X, Droplist)
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=size, random_state=42)
        return X_train, X_test, y_train, y_test