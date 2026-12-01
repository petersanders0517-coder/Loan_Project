from main import *

@st.cache_data
def Dataframe_Visuals_Page(Dataframe):

    DFN = Numerical_Columns(Dataframe).columns
    HP = []
    for f in Numerical_Columns(Dataframe):
        HP.append((Numerical_Columns(Dataframe)[f]))
    hist_dict = dict(zip(Numerical_Columns(Dataframe).columns, HP))

    st.write('# Histogram Plot for Each Numerical Column')
    tabs = st.tabs(list(hist_dict.keys()))

    for i, tab in enumerate(tabs):
        with tab: 
            st.subheader(list(hist_dict.keys())[i])
            plt.figure(figsize=(8,3))
            Hist_Plot_List(HP[i], DFN[i])
            st.pyplot(plt)
    
    
    DFC = Categorical_Columns(Dataframe).columns
    HP = []
    for f in Categorical_Columns(Dataframe):
        HP.append((Categorical_Columns(Dataframe)[f]))
    Bar_dict = dict(zip(Dataframe.columns, HP))

    st.write('# Bar Plot for Each Categorical Column')
    tabs = st.tabs(list(Bar_dict.keys()))

    for i, tab in enumerate(tabs):
        with tab: 
            st.subheader(list(Bar_dict.keys())[i])
            plt.figure(figsize=(8,3))
            Bar_Plot_List(HP[i], DFC[i])
            st.pyplot(plt)
    

    BP = []
    for f in Numerical_Columns(Dataframe):
        BP.append((Numerical_Columns(Dataframe)[f]))
    box_dict = dict(zip(Numerical_Columns(Dataframe).columns, HP))

    st.write('# Box Plot for Each Column')
    tabs = st.tabs(list(box_dict.keys()))

    for i, tab in enumerate(tabs):
        with tab: 
            st.subheader(list(box_dict.keys())[i])
            plt.figure(figsize=(8,3))
            Box_Plot_List(HP[i], DFN[i])
            st.pyplot(plt)
