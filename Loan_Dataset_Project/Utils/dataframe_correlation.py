from main import *

"Creates the Dataframe Correlation Page"
@st.cache_data
def Dataframe_Correlation_Page(Dataframe, TF, Redundancy):
    """
    Creates the Dataframe Correlation Page.

    Parameters:
    Dataframe: The Pandas Dataframe being used.
    TF: True False; sets whether heatmap shows annotations.
    Redundancy: Sets the redundancy level for Feature_Redundant, higher level 
    """
    st.write('# Correlation Matrix for Dataframe')
    st.write(Correlation_Matrix(Dataframe))

    CM = Correlation_Matrix(Dataframe)
    corr_table = []
    for f in CM:
        corr_table.append(CM[f])
    corr_dict = dict(zip(CM.columns, corr_table))

    st.write('# Correlation Table for Each Column')
    tabs = st.tabs(list(corr_dict.keys()))

    for i, tab in enumerate(tabs):
        with tab:
            st.subheader(list(corr_dict.keys())[i])
            st.table(corr_dict[list(corr_dict.keys())[i]])

    st.write('# Correlation Heatmap')
    plt.figure(figsize=(10,8))
    Heatmap(Dataframe, TF)
    st.pyplot(plt)

    cop = Feature_Redundant(Dataframe, Redundancy)
    cop = cop[cop['F1'] != cop['F2']]
    st.write("# Feature Redundancy")
    st.write(cop)