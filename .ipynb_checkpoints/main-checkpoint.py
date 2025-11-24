from src.datascience import logger
from src.datascience.pipeline.data_ingestion import DataIngestionTrainingPipeline
from src.datascience.pipeline.data_validation import DataValidationTrainingPipeline
from src.datascience.pipeline.data_transformation_pipe import DataTransformationTrainingPipeline
from src.datascience.pipeline.model_trainer_pipeline import ModelTrainingPipeline

# STAGE_NAME = "DATA INGESTION STAGE"

# try:
#     logger.info(f"{STAGE_NAME} started")
#     data_ingestion = DataIngestionTrainingPipeline()
#     data_ingestion.initiate_data_ingestion()
#     logger.info(f"{STAGE_NAME} ended")
# except Exception as e:
#     logger.exception(e)
#     raise e

# STAGE_NAME = "DATA VALIDATION STAGE"

# try:
#     logger.info(f"{STAGE_NAME} started")
#     data_ingestion = DataValidationTrainingPipeline()
#     data_ingestion.initiate_data_validation()
#     logger.info(f"{STAGE_NAME} ended")
# except Exception as e:
#     logger.exception(e)
#     raise e

# STAGE_NAME = "DATA TRANSFORMATION STAGE"

# try:
#     logger.info(f"{STAGE_NAME} started")
#     data_transform = DataTransformationTrainingPipeline()
#     data_transform.transformData()
#     logger.info(f"{STAGE_NAME} completed")
# except Exception as e:
#     raise e

STAGE_NAME = "MODEL TRAINING STAGE"

try:
    logger.info(f"{STAGE_NAME} started")
    model_trainer = ModelTrainingPipeline()
    model_trainer.train_model()
    logger.info(f"{STAGE_NAME} completed")
except Exception as e:
    raise e