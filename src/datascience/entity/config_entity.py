from dataclasses import dataclass
from pathlib import Path

@dataclass
class DataIngestionConfig:
    root_dir:Path
    source_URL:str
    local_data_file:Path
    unzip_dir:Path

@dataclass
class DataValidationConfig:
    root_dir:Path
    STATUS_FILE:str
    unzip_data_dir:Path
    all_schema:dict

@dataclass
class DataTransformationConfig:
    root_dir: Path
    data_path: Path
    target_col: dict

@dataclass
class ModelTrainerConfig:
    root_dir: Path
    X_train_path: Path
    X_test_path: Path
    y_train_path: Path
    y_test_path: Path
    model_name: str
    alpha: float
    l1_ratio: float
    