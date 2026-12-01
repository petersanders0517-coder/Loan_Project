from main import *

"Creates the Dataframe Target Page"
@st.cache_data
def Dataframe_Target_Page(Dataframe, Target):
    
    st.write("# Target Details")
    ColsN = ['Mean', 'Standard Deviation',
            'Minimum Value', 'Maximum Value',
            'Null Percent Check', 'Data Type',
            'Skewness', "Percentile of 0 Observations"]
    
    ColsC = ['Odds', 'Null Percent Check', 'DataType',
             'Skewness', "Count of 1", 
             'Count of 0']
    TA = []
    if pd.api.types.is_categorical_dtype(Dataframe[Target]):
        TA.append(round(Dataframe_Odds(Dataframe)[Target], 4))
        TA.append(Null_Percent_Check(Dataframe)[Target])
        TA.append(Type_Check(Dataframe)[Target])
        TA.append(round(Target_Skewness_Categorical(Dataframe, Target), 4))
        TA.append(Dataframe_Value_Count(Dataframe, Target, 1))
        TA.append(Dataframe_Value_Count(Dataframe, Target, 0))        
        DT = dict(zip(ColsC, TA))        
        st.table(DT)
    elif pd.api.types.is_numeric_dtype(Dataframe[Target]):
        TA.append(Dataframe[Target].mean())
        TA.append(Dataframe[Target].std())
        TA.append(Dataframe[Target].min())
        TA.append(Dataframe[Target].max())
        TA.append(Null_Percent_Check(Dataframe)[Target])
        TA.append(Type_Check(Dataframe)[Target])
        TA.append(Target_Skewness_Numerical(Dataframe, Target))
        TA.append(Zero_Perc_Target(Dataframe, Target))
        DT = dict(zip(ColsN, TA))
        st.table(DT)

    
    st.write('# Distribution Chart of Target')
    plt.figure(figsize=(8,6))
    Target_Distribution(Dataframe, Target)
    st.pyplot(plt)

        
    if pd.api.types.is_numeric_dtype(Dataframe[Target]):
        st.write('# Outliers in Target')
        st.write(Detect_Outliers_IQR(Dataframe, Target))
    else:
        pass

    SP = []
    for f in Dataframe:
        SP.append((Dataframe[f]))
    scatter_dict = dict(zip(Dataframe.columns, SP))

    st.write('# Scatter Plot Comparison of Target and Feature')
    tabs = st.tabs(list(scatter_dict.keys()))

    for i, tab in enumerate(tabs):
        with tab:
            st.subheader(list(scatter_dict.keys())[i])
            plt.figure(figsize=(8,6))
            Scatter_Plot(Dataframe, list(scatter_dict.keys())[i], Target, Plot_Type='Scatter')
            st.pyplot(plt)



