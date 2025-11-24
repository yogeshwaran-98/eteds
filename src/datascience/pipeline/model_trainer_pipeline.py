from src.datascience.config.configuration import ConfigurationManager
from src.datascience.components.model_trainer import ModelTrainer
from src.datascience import logger


STAGE_NAME = "MODEL TRAINING STAGE"

class ModelTrainingPipeline:
    def __init__(self):
        pass

    def train_model(self):
        try:
            config = ConfigurationManager()
            model_trainer_config = config.get_model_trainer_config()
            model_trainer = ModelTrainer(model_trainer_config)
            model_trainer.train_model()
        except Exception as e:
            raise e

if __name__=="__main__":
    try:
        logger.info(f"{STAGE_NAME} started")
        obj = ModelTrainingPipeline()
        obj.train_model()
        logger.info(f"{STAGE_NAME} completed")
    except Exception as e:
        raise e
   
    


