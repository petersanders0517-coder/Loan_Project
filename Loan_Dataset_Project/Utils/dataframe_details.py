from main import *

"Creates the Dataframe Details Page"
@st.cache_data
def Dataframe_Details_Page(Dataframe):

    st.write('# Dataframe Shape')
    DS = Dataframe_Shape(Dataframe)
    DT = {"Rows": DS[0], "Columns": DS[1]}
    st.table(DT)

    st.write('# Dataframe Summary')
    #First Row
    col1, col2, col3, col4, col5 = st.columns(5)


    with col1:
        st.write('Dataframe Numeric Mean')
        st.table(Dataframe_Mean(Numerical_Columns(Dataframe)))

    with col2:
        st.write('Dataframe Categorical Odds')
        st.table(Dataframe_Odds(Dataframe))
    with col3:
        st.write('Dataframe Standard Deviation')
        st.table(Dataframe_SD(Numerical_Columns(Dataframe)))

    with col4:
        st.write('Dataframe Minimum Values')
        st.table(Dataframe_Min(Numerical_Columns(Dataframe)))

    with col5:
        st.write('Dataframe Maximum Values')
        st.table(Dataframe_Max(Numerical_Columns(Dataframe)))

    col6, col7 = st.columns(2)

    with col6:
        st.write('Dataframe Unique Count')
        st.table(Unique_Count(Dataframe))

    with col7:
        st.write('Dataframe Type Check')
        st.table(Type_Check(Dataframe))

    col8, col9 = st.columns(2)

    with col8:
        st.write('Dataframe Null Percent Check')
        st.table(Null_Percent_Check(Dataframe))

    with col9:
        st.write('Dataframe Info')
        info_df = pd.DataFrame({
        "Column": Dataframe.columns,
        "Non-Null Count": Dataframe.notnull().sum().values,
        "Dtype": Dataframe.dtypes.values
        })
        st.table(info_df)

    col10, col11 = st.columns(2)

    with col10:
        st.write('Interquartile Ranges')
        st.table(IQR_Values(Dataframe))

    with col11:
        st.write('Number of Outlier Observations')
        st.table(Outlier_Summary(Dataframe))