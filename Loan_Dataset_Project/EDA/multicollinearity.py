import itertools
import numpy as np
import pandas as pd
from statsmodels.stats.outliers_influence import variance_inflation_factor # pyright: ignore[reportMissingImports]
from statsmodels.tools.tools import add_constant # pyright: ignore[reportMissingImports]

"Return Table of all Columns correlations with Target"
def Correlation_Matrix(Dataframe):
    """
    Creates a Correlation Matrix table for selected Dataframe.

    Parameters:
    Dataframe: Pandas Dataframe called.
    """
    cm = Dataframe.corr()
    return cm


def Feature_Redundant(Dataframe, Redundancy):
    """
    Calculates and returns the columns that are Feature Redundant

    Parameters:
    Dataframe: Pandas Dataframe called.
    Redundancy: The Redundancy Level Set.
    """
    FRT = Correlation_Matrix(Dataframe)
    threshold = Redundancy
    mask = FRT > .7
    stacked_mask = mask.stack()
    result_series = stacked_mask[stacked_mask]
    i = []
    c = []
    for (index, column), value in result_series.items():
        i.append(index)
        c.append(column)
    FR = []
    for p, pt in itertools.zip_longest(i, c):
        FR.append(FRT.loc[p, pt])
    cop = pd.DataFrame(i, c).reset_index().rename(columns={'index': 'F1', 0: 'F2'})
    cop["Correlation"] = FR
    cop = cop[cop['F1'] != cop['F2']]
    return cop

"Returns Table of all Variance Inflations Factor outputs for columns in Dataframe"
def Compute_Vif(Dataframe):
    """
    Computes and Returns a table of all Variance Inflation Factor outputs for columns in a Dataframe.

    Parameters:
    Dataframe: Pandas Dataframe called.
    """
    x = add_constant(Dataframe)
    vd = pd.DataFrame()
    vd['Feature'] = x.columns
    vd['VIF'] = [variance_inflation_factor(x.values, i) for i in range(x.shape[1])]
    return vd
