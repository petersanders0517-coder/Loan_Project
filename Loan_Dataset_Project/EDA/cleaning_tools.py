import pandas as pd
from sklearn.preprocessing import LabelEncoder, OneHotEncoder

"Creates a range from the "
def List_To_Range(LIST):
    """
    Returns the range of the number of objects within a list.

    Parameters:
    List: Any type list object can be passed through.
    """
    LR = range(len(LIST))
    return LR


"Extracts a List from things that can be read with len"
def List_Count_Range(LISTRANGE):
    """
    Returns a count of the number of lens in a list.

    Parameter:
    ListRange: Any object that can be read with lens can be input here.

    Example.
    A list with 5 objects will return a list with 0, 1, 2, 3, 4, 5 in it.
    """
    LR = list(List_To_Range(LISTRANGE))
    return LR

def Interaction_Term(Dataframe, Feature_1, Feature_2):
    """
    Returns the Interaction Term of two Features

    Parameters:
    Dataframe: The Pandas Dataframe being used.
    Feature_1: A column in the called Dataframe.
    Feature_2: Another Column in the called Dataframe.
    """
    IT = Dataframe[Feature_1] * Dataframe[Feature_2]
    return IT

def interaction_Term_Column(Dataframe, Feature_1, Feature_2):
    """
    Returns column interaction term with name Feature_1:Feature_2

    Parameters:
    Dataframe: The Pandas Dataframe being used.
    Feature_1: A column in the called Dataframe.
    Feature_2: Another Column in the called Dataframe.
    """
    ITC = pd.DataFrame(Interaction_Term(Dataframe, Feature_1, Feature_2))
    N = f'{Dataframe[Feature_1].name}:{Dataframe[Feature_2].name}'
    ITC = ITC.rename(columns={0: N})
    Dataframe[N] = ITC
    return Dataframe

def Object_to_Dummies(Dataframe, Column):
    DM = Dataframe[Column].str.get_dummies(sep=',').astype('category')
    MD = pd.merge(Dataframe, DM, left_index=True, right_index=True)
    DD = MD.drop(columns=[Column])
    return DD

def Object_to_Label_Encoding(Dataframe, Column):
    """"
    Replaces value in Column with Label Encoded values for ordinal use.

    Parameters:
    Dataframe: The Pandas Dataframe being used.
    Column: Column Variable called from Dataframe.   
    """
    LE = LabelEncoder().fit(Dataframe[Column])
    Dataframe[Column] = LE.transform(Dataframe[Column])
    Dataframe[Column] = Dataframe[Column].astype('category')
    return Dataframe

def Object_to_One_Hot_Encoding(Dataframe, Column):
    """"
    Replaces value in Column with One Hot Encoded values.

    Parameters:
    Dataframe: The Pandas Dataframe being used.
    Column: Column Variable called from Dataframe.   
    """
    LE = LabelEncoder().fit(Dataframe[Column])
    Dataframe[Column] = LE.transform(Dataframe[Column])
    Dataframe[Column] = Dataframe[Column].astype('category')
    return Dataframe

def Split_Target(Dataframe, Target):
    """
    Returns X and y variable, X maintaining all variables but the Target Variable
    y containing target variable.

    Parameters:
    Dataframe: The Pandas Dataframe being used.
    Target: Column Variable called from Dataframe.
    """
    X = Dataframe.drop(columns=[Target])
    y = Dataframe[Target]
    return X, y

def Dataframe_drop(Dataframe, Droplist):
    """
    Drops designated list of columns from dataframe. 

    parameters:
    Dataframe: The Pandas Dataframe being used.
    Droplist: List of columns to be dropped.
    """
    Dataframe = Dataframe.drop(columns=Droplist)
    return Dataframe

def Dataframe_Column_Change_Type(Dataframe, Column, New_type):
    """
    Changes selected column type of a selected column to another

    parameters:
    Dataframe: The Pandas Dataframe being used.
    Column: Column Variable called from Dataframe.
    New_Type: The new datatype that will be used.
    """
    Dataframe[Column] = Dataframe[Column].astype(New_type)
    return Dataframe