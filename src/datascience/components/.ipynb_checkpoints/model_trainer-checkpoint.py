import pandas as pd
import os
from src.datascience import logger
from sklearn.linear_model import ElasticNet
import joblib
from src.datascience.entity.config_entity import (ModelTrainerConfig)

class ModelTrainer:
    def __init__(self , config: ModelTrainerConfig):
        self.config = config
        config = self.config

    def train_model(self):
        X_train = pd.read_csv(self.config.X_train_path)
        X_test = pd.read_csv(self.config.X_test_path)
        y_train = pd.read_csv(self.config.y_train_path)
        y_test = pd.read_csv(self.config.y_test_path)

        
        lr = ElasticNet(alpha=self.config.alpha, l1_ratio=self.config.l1_ratio, random_state=42)

        lr.fit(X_train , y_train)

        joblib.dump(lr, os.path.join(self.config.root_dir, self.config.model_name))