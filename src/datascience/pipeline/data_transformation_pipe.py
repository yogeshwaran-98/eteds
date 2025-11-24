from src.datascience import logger
from src.datascience.config.configuration import ConfigurationManager
from src.datascience.components.data_transformation import DataTransformation

STAGE_NAME = 'DATA TRANSFORMATION STAGE'

class DataTransformationTrainingPipeline:
    def __init__(self):
        pass

    def transformData(self):
        try:
            config = ConfigurationManager()
            data_tranformation_config = config.get_data_transformation_config()
            data_transformation = DataTransformation(data_tranformation_config)
            data_transformation.train_test_split()
        except Exception as e:
            raise e

if __name__=="__main__":
    try:
        logger.info(f"{STAGE_NAME} started")
        obj = DataTransformationPipeline()
        obj.transformData()
        logger.info(f"{STAGE_NAME} completed")
    except Exception as e:
        raise e
        
    
    
