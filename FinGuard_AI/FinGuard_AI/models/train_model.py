from pathlib import Path
import numpy as np, pandas as pd, joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report, roc_auc_score

np.random.seed(42); n=2500
age=np.random.randint(21,66,n); income=np.random.randint(20000,180001,n); experience=np.maximum(0,age-21-np.random.randint(0,10,n))
loan=np.random.randint(50000,1500001,n); tenure=np.random.choice([12,24,36,48,60,84],n); existing_emi=np.random.randint(0,45001,n)
credit=np.random.randint(450,851,n); existing_loans=np.random.randint(0,5,n); prev=np.random.binomial(1,.09,n)
emp=np.random.choice([0,1,2],n,p=[.15,.7,.15]) # 0 self, 1 salaried, 2 business
foir=existing_emi/income
score=-3 + 3.5*foir + 1.7*(credit<600)+1.2*prev+0.7*(loan/income>12)+0.4*(existing_loans>=3)-0.003*(credit-650)
p=1/(1+np.exp(-score)); y=np.random.binomial(1,np.clip(p,.03,.95))
df=pd.DataFrame({'age':age,'monthly_income':income,'employment_type':emp,'experience_years':experience,'loan_amount':loan,'tenure_months':tenure,'existing_emi':existing_emi,'credit_score':credit,'existing_loans':existing_loans,'previous_default':prev,'default':y})
X=df.drop(columns='default'); Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=.2,random_state=42,stratify=y)
m=RandomForestClassifier(n_estimators=250,max_depth=8,class_weight='balanced',random_state=42).fit(Xtr,ytr)
pred=m.predict(Xte); prob=m.predict_proba(Xte)[:,1]
print('Accuracy:',round(accuracy_score(yte,pred),4)); print('ROC-AUC:',round(roc_auc_score(yte,prob),4)); print(classification_report(yte,pred))
joblib.dump(m,Path(__file__).with_name('credit_risk_model.pkl')); df.to_csv(Path(__file__).parents[1]/'dataset'/'synthetic_credit_risk.csv',index=False)
print('Saved model and synthetic demo dataset.')
