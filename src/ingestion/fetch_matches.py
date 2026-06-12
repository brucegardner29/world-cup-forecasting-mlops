import os 
import pandas as pd 
import requests 
from datetime import datetime 
from io import StringIO

from src.utils.logger import setup_logger
from src.config.config import load_config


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
    url = config["sources"]["matches_url"]

    ensure_dir(raw_path)
    df = download_data(url)
    file_name = generate_filename()
    file_path = os.path.join(raw_path, file_name)

    save_raw_data(df, file_path)
    
    logger.info("Ingestion pipeline completed successfully")


if __name__ == "__main__":
    run_pipeline()

#  if running from here doesnt work use: python -m src.ingestion.fetch_matches