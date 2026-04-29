import csv
import logging
from pathlib import Path

from url_normalize import url_normalize
from db.repository.frontier_repository import FrontierRepository

logger = logging.getLogger(__name__)
SEEDS_FILEPATH = Path(__file__).parent.parent.parent.parent / "data" / "seeds.csv"

def run():
    """Load seeds from CSV file."""
    logger.info(f"Loading seeds from {SEEDS_FILEPATH}")
    frontierRepo = FrontierRepository()
    
    with open(SEEDS_FILEPATH, newline='') as seedFile:
        seedReader = csv.reader(seedFile, delimiter=' ', quotechar='|')
        
        for seedUrls in seedReader:
            url = seedUrls.pop().strip()
            normalized_url = url_normalize(url)
            frontierRepo.add_frontier(url, normalized_url, 1)
        
        # print(frontierRepo.view_frontier())