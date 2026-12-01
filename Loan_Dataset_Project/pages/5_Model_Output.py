from main import *
from Scripts.training import *
from Scripts.training_data import *
from sklearn.metrics import confusion_matrix, classification_report, precision_score, recall_score, ConfusionMatrixDisplay
df = DF_cleaned

st.set_page_config(layout='wide')

#Data Cleaning

DL = ['person_emp_exp', 'cb_person_cred_hist_length']
X_train, X_test, y_train, y_test = Dataframe_Model_Prep_Classification(df, 'loan_status', size=.2, Droplist=DL)

t_list = [X_train, X_test]
X_train, X_test = Scale_Test_Train(t_list)

#Model Creation

model_Logistic = Logistic_Regression(X_train, y_train)

model_Decision_Tree = Decision_Tree_Model(X_train, y_train)

model_Random_Forest = Random_Forest_Model(X_train, y_train)

model_XGBoost = XGBoost_Model(X_train, y_train)

#Model Evals and Eval List Creation

model_logistic_evals = Classifier_Evaluation_Metrics(model_Logistic, X_train, X_test, y_train, y_test)

MLE = Metrics_to_List(model_logistic_evals)

model_Decision_Tree_evals = Classifier_Evaluation_Metrics(model_Decision_Tree, X_train, X_test, y_train, y_test)

MDTE = Metrics_to_List(model_Decision_Tree_evals)

model_Random_Forest_evals = Classifier_Evaluation_Metrics(model_Random_Forest, X_train, X_test, y_train, y_test)

MRFE = Metrics_to_List(model_Random_Forest_evals)

model_XGBoost_evals = Classifier_Evaluation_Metrics(model_XGBoost, X_train, X_test, y_train, y_test)

MXGBE = Metrics_to_List(model_XGBoost_evals)

#Streamlit Setup

MS = [MLE, MDTE, MRFE, MXGBE]

MN = ['Logistic Regression', 'Decision Tree', 'Random Forest', 'XGBoost Model']

Model_dict = dict(zip(MN, MS))

st.write('# Model Summary for Each Model')
tabs = st.tabs(list(Model_dict.keys()))

for i, tab in enumerate(tabs):
    with tab: 
        st.subheader(list(Model_dict.keys())[i])

        col1, col2 = st.columns(2)

        with col1:
            st.write("Training Classification Report")
            st.table(Model_dict[list(Model_dict.keys())[i]][0])

        with col2:
            st.write("Test Classification Report")
            st.table(Model_dict[list(Model_dict.keys())[i]][1])

        col3, col4 = st.columns(2)
        
        with col3:
            st.write("# Train ROC_AUC Score")
            st.header(Model_dict[list(Model_dict.keys())[i]][2])

        with col4:
            st.write("# Test ROC_AUC Report")
            st.header(Model_dict[list(Model_dict.keys())[i]][3])

        col5, col6 = st.columns(2)

        with col5:
            st.write("# Train Confusion Matrix")
            plt.figure(figsize=(1,1))
            Model_dict[list(Model_dict.keys())[i]][4].plot()
            st.pyplot(plt)

        with col6:
            st.write("# Test Confusion Matrix")
            plt.figure(figsize=(1,1))
            Model_dict[list(Model_dict.keys())[i]][5].plot()
            st.pyplot(plt)
