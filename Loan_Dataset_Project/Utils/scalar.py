import pandas as pd
import statsmodels.api as sm
from sklearn.preprocessing import StandardScaler

def Data_Scalar(Dataframe, scale_method=StandardScaler):
    """
    Scales data to normalize it.

    Applicable scale_methods: MinMaxScaler, StandardScaler, and RobustScaler.
    Defaults to Standard Scaler.

    parameters:
    Dataframe: The Pandas Dataframe being used.
    scale_method: The method of scaling the data utilizes.
    """
    from sklearn.preprocessing import MinMaxScaler
    from sklearn.preprocessing import StandardScaler
    from sklearn.preprocessing import RobustScaler

    scaler = scale_method()
    df_scaled = pd.DataFrame(scaler.fit_transform(Dataframe), columns=Dataframe.columns)
    return df_scaled

def Scale_Test_Train(DataframeList, scale_method=StandardScaler, Utilization='Classification'):
    """
    Returns X_train, X_test, y_train, y_test scaled. 

    Applicable scale_methods: MinMaxScaler, StandardScaler, and RobustScaler.
    Defaults to Standard Scaler.

    If Utilization is for Interpretation:
    Removes and Readds constant.

    parameters:
    Dataframe: The Pandas Dataframe being used.
    scale_method: The method of scaling the data utilizes.
    Utilization: Whether the data will be scaled with classification or interpretation in mind.   
    """
    if Utilization == 'Classification':
        SD = []
        for f in DataframeList:
            SD.append(Data_Scalar(pd.DataFrame(f), scale_method))
        X_train, X_test = SD[0], SD[1]
        return X_train, X_test

    elif Utilization == 'Interpretation':
        SD = []
        for f in DataframeList:
            SD.append(Data_Scalar(pd.DataFrame(f), scale_method))
        X_train, X_test = SD[0], SD[1]        
        X_train = X_train.drop(columns='const')
        X_test = X_test.drop(columns='const')
        X_train = sm.add_constant(X_train)
        X_test = sm.add_constant(X_test)
        return X_train, X_test