from src.datascience.entity.config_entity import (DataTransformationConfig)
import os
from src.datascience import logger
from sklearn.model_selection import train_test_split
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
import joblib

class DataTransformation:
    def __init__(self , config : DataTransformationConfig):
        self.config = config
        

    def train_test_split(self):
        #separate the features and target
        data = pd.read_csv(self.config.data_path)
        target_col = self.config.target_col.name

        X = data.drop(columns=[target_col])
        y = data[target_col]

        #train test split

        X_train , X_test , y_train , y_test = train_test_split(X,y,test_size=0.20 , random_state=42)
        logger.info(f"Training set: {X_train.shape}, Test set: {X_test.shape}")

        #processing pipeline

        numeric_features = X_train.select_dtypes(include = ['int64','float64']).columns.tolist()
        numeric_pipeline = Pipeline(
            steps=[
                ("scaler" , StandardScaler())
            ]
        )

        preprocessor = ColumnTransformer(
            transformers=[
                ("num", numeric_pipeline, numeric_features)
            ],
             remainder='passthrough'
        )

        preprocessor.fit(X_train)
        X_train_transformed = preprocessor.transform(X_train)
        X_test_transformed = preprocessor.transform(X_test)

        os.makedirs(self.config.root_dir, exist_ok=True)

        X_train_df = pd.DataFrame(
            X_train_transformed,
            columns= preprocessor.get_feature_names_out()
        )

        X_test_df = pd.DataFrame(
            X_test_transformed,
            columns= preprocessor.get_feature_names_out()
        )

        X_train_df.to_csv(os.path.join(self.config.root_dir, "X_train.csv"), index=False)
        X_test_df.to_csv(os.path.join(self.config.root_dir, "X_test.csv"), index=False)

        y_train.to_csv(os.path.join(self.config.root_dir, "y_train.csv"), index=False)
        y_test.to_csv(os.path.join(self.config.root_dir, "y_test.csv"), index=False)