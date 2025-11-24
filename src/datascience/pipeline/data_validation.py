from src.datascience.config.configuration import ConfigurationManager
from src.datascience.components.data_validation import DataValidation


STAGE_NAME = "DATA VALIDATION"

class DataValidationTrainingPipeline:
     def __init__(self):
        pass

     def initiate_data_validation(self):
        config = ConfigurationManager()
        data_validation_config = config.get_data_validation_config()
        data_validation = DataValidation(data_validation_config)
        data_validation.validate_all_cols()

if __name__ =="__main__":
    try:
        logger.info(f"==={STAGE_NAME} started")
        obj = DataValidationTrainingPipeline()
        obj.initiate_data_validation()
        logger.info(f"==={STAGE_NAME} completed")
    except Exception as e:
        logger.info(e)
        raise e
    
    
    