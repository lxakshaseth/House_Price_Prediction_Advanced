import pandas as pd
import pickle
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import GridSearchCV

df = pd.read_csv("data/housing.csv")
X = df.drop("price", axis=1)
y = df["price"]

num = ["area","bedrooms","bathrooms","stories","parking"]
cat = ["location","furnishing"]

preprocessor = ColumnTransformer([
    ("num","passthrough",num),
    ("cat",OneHotEncoder(handle_unknown="ignore"),cat)
])

model = RandomForestRegressor(random_state=42)

pipe = Pipeline([
    ("preprocessor",preprocessor),
    ("model",model)
])

params = {
    "model__n_estimators":[100,200],
    "model__max_depth":[None,10,20]
}

grid = GridSearchCV(pipe,params,cv=3)
grid.fit(X,y)

with open("model/best_model.pkl","wb") as f:
    pickle.dump(grid.best_estimator_,f)

print("Model trained & saved")
