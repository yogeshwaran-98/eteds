import os
from src.datascience import logger
import pandas as pd
from src.datascience.entity.config_entity import (DataValidationConfig)

class DataValidation:
    def __init__(self, config: DataValidationConfig):
        self.config = config

    def validate_all_cols(self) -> bool:
        try:
            
            validation_status = None
           
        
            data = pd.read_csv('artifacts/data_ingestion/winequality-red.csv')
            
            csv_cols = list(data.columns)
            
            schema_cols = list(self.config.all_schema.keys())
    
            missing_cols = set(schema_cols) - set(csv_cols)
            missing_cols_nos = len(missing_cols)
    
            extra_cols = set(csv_cols) - set(schema_cols)
            extra_cols_nos = len(extra_cols)
    
            csv_duplicates = list({col for col in csv_cols if csv_cols.count(col) > 1})
            schema_duplicates = list({col for col in schema_cols if schema_cols.count(col) > 1})
    
            os.makedirs(os.path.dirname(self.config.STATUS_FILE), exist_ok=True)
    
            if missing_cols or extra_cols or csv_duplicates or schema_duplicates :
                validation_status = False
                with open(self.config.STATUS_FILE , 'w') as f:
                    f.write(f" Validation status :{validation_status} \n")
                    f.write(f"""Missing columns in CSV : {len(missing_cols)} - {missing_cols}
                              Extra columns: {len(extra_cols)} - {extra_cols}
                              CSV duplicates: {csv_duplicates}
                              Schema duplicates: {schema_duplicates}""")

                logger.info("Validation completed , Check status !!")
                return validation_status
            else:
                with open(self.config.STATUS_FILE, 'w') as f:
                    validation_status= True
                    f.write(f"Validation status: {validation_status}")

                logger.info("Validation completed , Check status !!")
                return validation_status

        except Exception as e:
            raise e

        

        

        