from main import *
from sklearn.metrics import confusion_matrix, classification_report, precision_score, recall_score, roc_auc_score, ConfusionMatrixDisplay
from sklearn import tree
from sklearn.ensemble import RandomForestClassifier
import xgboost as xgb

def Logistic_Regression(Dataframe, Target, random_state=42, Class_weight=None, solver='lbfgs', max_iter=100):
    """
    Runs logistic Regression Model
    
    Parameters:
    Dataframe: The Pandas Dataframe being used.
    Target: A Column in a Pandas Dataframe.
    random_state: Allows reproducibility of model across testing and training, default set to 42.
    class_weight: Class weights for class imbalance, default set to None.
    solver: method of solving for model, default set to lbfgs
    max_iter: maximum quantity of iterations for model, default is 100.
    """
    model = LogisticRegression(random_state=random_state, solver=solver, class_weight=Class_weight, max_iter=max_iter)
    model = model.fit(Dataframe, Target)
    return model

def Decision_Tree_Model(Dataframe, Target, max_depth=3, random_state=42, class_weight=None):
    """
    Runs Decision Tree Model
    
    Parameters:
    Dataframe: The Pandas Dataframe being used.
    Target: A Column in a Pandas Dataframe.
    random_state: Allows reproducibility of model across testing and training, default set to 42.
    class_weight: Class weights for class imbalance, default set to None.
    max_depth=max_depth
    """
    modelTree = tree.DecisionTreeClassifier(random_state=random_state, max_depth=max_depth, class_weight=class_weight).fit(Dataframe, Target)
    modelTree = modelTree.fit(Dataframe, Target)
    return modelTree

def Random_Forest_Model(Dataframe, Target, max_depth=3, random_state=42, class_weight=None):
    """
    Runs Random Forest Model
    
    Parameters:
    Dataframe: The Pandas Dataframe being used.
    Target: A Column in a Pandas Dataframe.
    random_state: Allows reproducibility of model across testing and training, default set to 42.
    class_weight: Class weights for class imbalance, default set to None.
    max_depth=max_depth
    """
    modelForest = RandomForestClassifier(random_state=random_state, max_depth=max_depth, class_weight=class_weight).fit(Dataframe, Target)
    modelForest = modelForest.fit(Dataframe, Target)
    return modelForest

def XGBoost_Model(Dataframe, Target, max_depth=3, random_state=42, learning_rate=None, n_estimators=None):
    """
    Runs Decision Tree Model
    
    Parameters:
    Dataframe: The Pandas Dataframe being used.
    Target: A Column in a Pandas Dataframe.
    random_state: Allows reproducibility of model across testing and training, default set to 42.
    class_weight: Class weights for class imbalance, default set to None.
    max_depth=max_depth
    """
    modelXGB = xgb.XGBClassifier(random_state=random_state, learning_rate=learning_rate, n_estimators=n_estimators, max_depth=max_depth).fit(Dataframe, Target)
    modelXGB = modelXGB.fit(Dataframe, Target)
    return modelXGB

def Classifier_Evaluation_Metrics(model, Training_X, Testing_X, Training_y, Testing_y):
    """
    Returns Evaluation Metrics for Prediction modelling.
    Returns Evaluations for both Training and Testing Models.

    Parameters:
    model: The model run through the function.
    Training_X: Training Exogenous Data for the model.
    Testing_X: Testing Exogenous Variables for model.
    Training_y: Training Endogenous Data for the model.
    Testing_y: Testing Endogenous Data for the model.    
    """
    EM = {}
    train_predict = model.predict(Training_X)
    test_predict = model.predict(Testing_X)
    EM["TrainCR"] = classification_report(Training_y, train_predict, output_dict=True)
    EM["TestCR"] = classification_report(Testing_y, test_predict, output_dict=True)
    EM["RAS_Train"] = roc_auc_score(Training_y, train_predict)
    EM["RAS_Test"] = roc_auc_score(Testing_y, test_predict)
    EM["Train_Matrix"] = ConfusionMatrixDisplay.from_predictions(Training_y, train_predict)
    EM["Test_Matrix"] = ConfusionMatrixDisplay.from_predictions(Testing_y, test_predict)
    return EM

def Metrics_to_List(CEM):
    """
    Converts Classification Metrics to list for Streamlit Deployment.

    Parameters:
    CEM: The Classification Evaluation Metric Dictionary.
    """
    met = []
    for f in CEM:
        met.append(CEM[f])
    return met