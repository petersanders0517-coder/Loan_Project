import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import missingno as msno


def Scatter_Plot(Dataframe, Feature1, Feature2, Plot_Type="Scatter"):
    """
    Returns Scatter_Plot for two features in Dataframe
    
    Parameters:
    Dataframe: Pandas Dataframe called.
    Feature_1: A Column in a Pandas Dataframe.
    Feature_2: A Column in a Pandas Dataframe.
    Plot_Type: Chooses between three options, Scatter, Stripplot, and Swarm Plot. (Scatter, Strip, and Swarm)
    """
    if Plot_Type == "Scatter":
        plt.scatter(Dataframe[Feature1], Dataframe[Feature2])
        plt.xlabel(f'{Feature1}')
        plt.ylabel(f'{Feature2}')
        plt.title(f"Relationship between {Feature1} & {Feature2}")
        plt.show()
    elif Plot_Type == "Strip":
        sns.catplot(Dataframe, x = Feature1, y = Feature2, kind="strip")
        plt.xlabel(f'{Feature1}')
        plt.ylabel(f'{Feature2}')
        plt.title(f"Relationship between {Feature1} & {Feature2}")
        plt.show()
    elif Plot_Type == "Swarm":
        sns.catplot(Dataframe, x = Feature1, y = Feature2, kind="swarm")
        plt.xlabel(f'{Feature1}')
        plt.ylabel(f'{Feature2}')
        plt.title(f"Relationship between {Feature1} & {Feature2}")
        plt.show()
    else:
        print("Error: Not Valid Plot_Type")

def Scatter_Plot_Target(Dataframe, Target):
    """
    "Returns Scatter Plot for Target in Dataframe"
    
    Parameters:
    Dataframe: Pandas Dataframe called.
    Target: A Column in a Pandas Dataframe.
    """
    for f in (Dataframe):
        Scatter_Plot(Dataframe, f, Target)


def Heatmap(Dataframe, TF=True):
    """
    Returns Heatmap for Dataframe
    
    Parameters:
    Dataframe: Pandas Dataframe called.
    TF: True or False. Set to True for annotations on, False for annotations off.
    """
    fig, ax = plt.subplots(figsize=(8, 6))
    sns.heatmap(Dataframe.corr(), cmap='crest', annot=TF)
    plt.show()


def Missingness(Dataframe):
    """
    Returns Barplots visualizing missing data in Dataframe
    
    Parameters:
    Dataframe: Pandas Dataframe called.
    """
    msno.bar(Dataframe)
    plt.show()