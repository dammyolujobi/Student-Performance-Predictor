from sklearn.model_selection import train_test_split
import matplotlib.pyplot as plt
import numpy as np
from sklearn.preprocessing import OneHotEncoder,StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestRegressor
import pandas as pd
from sklearn.pipeline import Pipeline

data_url = "C://Users//USER//Downloads//Student Performance//data//student-mat.csv"

raw_df = pd.read_csv(data_url,header=0,sep=";")


df = raw_df.dropna()


X = df.drop('G3',axis=1)
y = df["G3"]

X_train, X_test, y_train, y_test = train_test_split(X,y, test_size=0.2, random_state= 42)

cat_cols =  X_train.select_dtypes(include = "object").columns
num_cols =  X_train.select_dtypes(exclude = "object").columns

preprocessor = ColumnTransformer(
    transformers= [
        ("num",StandardScaler(),num_cols),
        ("cat",OneHotEncoder(handle_unknown="ignore"),cat_cols)
    ]
)

model = RandomForestRegressor(random_state=42)

pipeline = Pipeline(
    steps= [
        ("preprocessing",preprocessor),
        ("model",model),
    ]
)

pipeline.fit(X_test,y_test)

print(pipeline.score(X_test,y_test))

