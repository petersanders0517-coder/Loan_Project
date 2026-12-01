import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

def Numerical_Columns(Dataframe):
    """
    Cleas dataframe to numerical features only
    
    Parameters:
    Dataframe: Pandas Dataframe called.
    """
    NC = Dataframe.select_dtypes(exclude=['category', 'object'])
    return NC

def Categorical_Columns(Dataframe):
    """
    Cleans dataframe to categorical featuers only
    
    Parameters:
    Dataframe: Pandas Dataframe called.
    """
    CC = Dataframe.select_dtypes(include=['category', 'object'])
    return CC
    
def Hist_Plot(Dataframe, Column):
    """
    Plots a Histogram for a column in a Dataframe
    
    Parameters:
    Dataframe: Pandas Dataframe called.
    Column: A Column in a Pandas Dataframe.
    """
    sns.histplot(Dataframe[Column], kde=True)
    plt.title("Histogram Plot of {}".format(Column))

    plt.axvline(Dataframe[Column].mean(), color='red', linestyle = '--', label = 'Mean')
    plt.axvline(Dataframe[Column].median(), color = 'green', linestyle= '-', label='Median')

    plt.legend()
    plt.show()

def Hist_Plot_List(L, Title):
    """
    Plots a Histogram for a List.
    
    Parameters:
    L: List called.
    Title: The feature name of the data.
    """
    sns.histplot(L, kde=True)
    plt.title("Histogram Plot of {}".format(Title))

    plt.axvline(L.mean(), color='red', linestyle = '--', label = 'Mean')
    plt.axvline(L.median(), color = 'green', linestyle= '-', label='Median')

    plt.legend()
    plt.show()


def Hist_Plot_all(Dataframe):
    """
    Plots Histograms for all numeric Columns in a Dataframe
    
    Parameters:
    Dataframe: Pandas Dataframe called.
    """
    for f in Dataframe:
        Hist_Plot(Numerical_Columns(Dataframe), f)


def Bar_Plot(Dataframe, Column, hue=None):
    """
    Plots a Barplot for a column in a Dataframe
    
    Parameters:
    Dataframe: Pandas Dataframe called.
    Column: A Column in a Pandas Dataframe.
    """

    sns.barplot(data=Dataframe[Column])
    plt.title("Barplot of {}".format(Column))
    plt.show()


def Bar_Plot_List(L, Title):
    """
    Plots a Histogram for a List.
    
    Parameters:
    List: Any type list object can be passed through.
    Title: The feature name of the data.
    """
    sns.countplot(x=L)
    plt.title("Bar Plot of {}".format(Title))
    plt.xlabel("{}".format(Title))
    plt.show()

def Bar_Plot_All(Dataframe):
    """
    Plots a Barplot for all Categorical Columns in a Dataframe
    
    Parameters:
    Dataframe: Pandas Dataframe called.
    """
    CC = Categorical_Columns(Dataframe)
    for f in CC:
        Bar_Plot(CC, f)


def Box_Plot(Dataframe, Column):
    """
    Plots a Boxplot for a column in a Dataframe
    
    Parameters:
    Dataframe: Pandas Dataframe called.
    Column: A Column in a Pandas Dataframe.
    """
    sns.boxplot(Dataframe[Column])
    plt.title("BoxPlot of {}".format(Column))

    plt.legend()
    plt.show()

def Box_Plot_List(L, Title):
    """
    Plots a Boxplot for a List.
    
    Parameters:
    L: List called.
    Title: The feature name of the data.
    """
    sns.boxplot(L)
    plt.title("Box Plot Plot of {}".format(Title))

    plt.legend()
    plt.show()

def Box_Plot_all(Dataframe):
    """
    Plots a BoxPlot for all Numerical Columns in a Dataframe
    
    Parameters:
    Dataframe: Pandas Dataframe called.
    """
    NC = Numerical_Columns(Dataframe)
    for f in NC:
        Box_Plot(NC, f)


def Skewness_Numerical(Dataframe):
    """
    Measures Skewness for Numerical Columns in Dataframe
    
    Parameters:
    Dataframe: Pandas Dataframe called.
    """
    SK = Dataframe.select_dtypes(include='number').skew()
    return SK

def Skewness_Categorical(Dataframe):
    """
    Measures Skewness for Categorical Columns in Dataframe
    
    Parameters:
    Dataframe: Pandas Dataframe called.
    """
    cat_cols = Dataframe.select_dtypes(['category']).columns
    ST = Dataframe[cat_cols].apply(lambda x: x.cat.codes.skew())
    return ST

'Measures Kurtosis for Columns in Dataframe'
def Kurtosis(Dataframe):
    """
    Measures Kurtosis for Columns in Dataframe
    
    Parameters:
    Dataframe: Pandas Dataframe called.
    """
    KT = Dataframe.select_dtypes(include='number').kurtosis()
    return KT

'Returns Percentiles for Columns in a Dataset'
def Percentiles(Dataframe, Column):
    """
    Returns Percentiles for Columns in a Dataset
    
    Parameters:
    Dataframe: Pandas Dataframe called.
    Column: A Column in a Pandas Dataframe.
    """
    min, q1, median, q3, max = np.percentile(Dataframe[Column], [0, 25, 50, 75, 100])
    PC = dict(zip(['min', 'q1', 'median', 'q3', 'max'], [min, q1, median, q3, max]))
    return PC

'Creates a dictionary for all Columns in a Dataset'
def Percentiles_All(Dataframe):
    """
    Creates a dictionary for all Columns in a Dataset
    
    Parameters:
    Dataframe: Pandas Dataframe called.
    """
    PCA = []
    for f in Dataframe:
        PCA.append(Percentiles(Dataframe, f))
    PCAD = dict(zip(Dataframe.columns, PCA))
    return PCAD


def Frequency_Table(Dataframe, Column):
    """
    Returns Frequency Tables for a column in Dataframe
    
    Parameters:
    Dataframe: Pandas Dataframe called.
    """
    FT = pd.DataFrame(Dataframe[Column].value_counts())
    return FT

