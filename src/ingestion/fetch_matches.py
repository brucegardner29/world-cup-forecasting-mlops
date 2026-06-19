import os 
import pandas as pd 
import requests 
from datetime import datetime 
from io import StringIO

from src.utils.logger import setup_logger
from src.config.config import load_config
from src.validation.validator import MatchDataValidator
from src.processing.clean_matches import clean_matches
from src.features.build_features import build_features


logger = setup_logger("ingestion")



def ensure_dir(path: str):
    """Ensure directory exists."""
    os.makedirs(path, exist_ok = True)


def generate_filename():
    """Create versioned filename for raw data snapshot"""
    today = datetime.now().strftime("%Y-%m-%d")
    return f"matches_{today}.csv"

def download_data(url: str) -> pd.DataFrame:
    """Download dataset from remote source."""
    try: 
        logger.info(f"Downloading data from {url}")

        response = requests.get(url, timeout=10)

        response.raise_for_status

        df = pd.read_csv(StringIO(response.text)) 

        logger.info(f"Downloaded dataset with {len(df)} rows") 

        return df     

    except Exception as e:
        logger.error(f"Failed to download data: {str(e)}")
        raise  

 

def save_raw_data(df: pd.DataFrame, path: str):
    """Save raw dataset snapshot."""
    df.to_csv(path, index=False)
    logger.info(f"Saved raw data to {path}")






def run_pipeline():
    """Main ingestion pipeline."""
    

    config = load_config()

    raw_path = config["data"]["raw_path"]
    validated_path = config["data"]["validated_path"]
    cleaned_path = config["data"]["cleaned_path"]
    features_path = config["data"]["features_path"]
    url = config["sources"]["matches_url"]

    ensure_dir(raw_path)
    ensure_dir(validated_path)
    ensure_dir(cleaned_path)
    ensure_dir(features_path)

    df = download_data(url)
    file_name = generate_filename()

    raw_file_path = os.path.join(raw_path, file_name)
    save_raw_data(df, raw_file_path)
    logger.info(f"Raw data saved to {raw_file_path}")

    validator = MatchDataValidator()
    df_valid = validator.validate(df)


    validated_file_path = os.path.join(validated_path, file_name.replace("raw", "validated"))

    df_valid.to_csv(validated_file_path, index=False)
    logger.info(f"Validated data saved to {validated_file_path}")

    df_clean = clean_matches(df_valid)

    cleaned_file = os.path.join(
        cleaned_path,
        file_name
    )

    save_raw_data(
        df_clean,
        cleaned_file
    )

    logger.info(
        f"Cleaned data saved to {cleaned_file}"
    )
    

    df_features = build_features(df_clean)

    features_file = os.path.join(
    features_path,
    file_name
    )

    save_raw_data(
        df_features,
        features_file
    )

    logger.info(
        f"Feature data saved to {features_file}"
    )
    
    logger.info("Ingestion pipeline completed successfully")


if __name__ == "__main__":
    run_pipeline()

#  if running from here doesnt work use: python -m src.ingestion.fetch_matches