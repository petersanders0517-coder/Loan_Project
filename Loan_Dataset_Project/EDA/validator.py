import os
import numpy as np
import pandas as pd



def Head(Dataframe):
    """
    Returns the First five rows of the dataframe
    
    Parameters:
    Dataframe: Pandas Dataframe called.
    """
    head = Dataframe.head(5)
    return head



def Column_Check(Dataframe): 
    """
    Checks for Columns in the Dataframe
    
    Parameters:
    Dataframe: Pandas Dataframe called.
    """
    CC = []
    for d in Dataframe:
        if d in Dataframe:
            CC.append('{}: Present'.format(d))
        else:
            CC.append('{}: Not Presnt')
    return CC


def Null_Check(Dataframe):
    """
    Checks for null variables in the dataframe
    
    Parameters:
    Dataframe: Pandas Dataframe called.
    """
    NC = print("\nChecking for Null Values: \n{}".format(Dataframe.isna().sum()))
    return NC



def Duplicated_Check(Dataframe):
    """
    Checks for duplicated records in the dataframe
    
    Parameters:
    Dataframe: Pandas Dataframe called.
    """
    DC = []
    if Dataframe.duplicated().all() == True:
        DC.append("Duplicates Present")
    else:
        DC.append("No Duplicates Present")
    return DC


def Constant_Check(Dataframe):
    """
    Checks for if the Dataframe has constant columns, will return True if constant, False if not constant
    
    Parameters:
    Dataframe: Pandas Dataframe called.
    """
    CC = []
    for f in Dataframe:
        if Dataframe[f].nunique() == 1:
            CC.append('{}: Constant'.format(f))
        else:
            CC.append('{}: Not Constant'.format(f))
    return CC
