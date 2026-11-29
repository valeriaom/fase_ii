import json
from pathlib import Path
import numpy as np
from sklearn.metrics import fbeta_score,precision_score,recall_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from training.pipeline import FEATURES,synthetic_data

def evaluate_thresholds(output='evidence/threshold_experiment.json'):
    df=synthetic_data(4000,42)
    X=df[FEATURES];y=df.salida
    X_train,_,y_train,_=train_test_split(X,y,test_size=.2,stratify=y,random_state=42)
    X_fit,X_val,y_fit,y_val=train_test_split(X_train,y_train,test_size=.25,stratify=y_train,random_state=42)
    pre=ColumnTransformer([('num',Pipeline([('impute',SimpleImputer(strategy='median')),('scale',StandardScaler())]),FEATURES)])
    model=Pipeline([('preprocess',pre),('classifier',LogisticRegression(max_iter=1000,random_state=42,class_weight='balanced'))])
    model.fit(X_fit,y_fit);prob=model.predict_proba(X_val)[:,1]
    results=[]
    for threshold in np.round(np.arange(.15,.851,.05),2):
        pred=(prob>=threshold).astype(int)
        results.append({'threshold':float(threshold),
                        'f2':float(fbeta_score(y_val,pred,beta=2,zero_division=0)),
                        'precision':float(precision_score(y_val,pred,zero_division=0)),
                        'recall':float(recall_score(y_val,pred,zero_division=0))})
    report={'scope':'synthetic validation only','validation_rows':len(y_val),'objective':'F2',
            'baseline':next(v for v in results if np.isclose(v['threshold'],.5)),
            'selected_candidate':max(results,key=lambda v:v['f2']),
            'candidates':results,'decision':'research candidate only; no production threshold change'}
    dest=Path(output);dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(json.dumps(report,indent=2))
    return report
if __name__=='__main__': print(json.dumps(evaluate_thresholds(),indent=2))
