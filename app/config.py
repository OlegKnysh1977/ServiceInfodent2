import os
from dotenv import load_dotenv

load_dotenv("..\\..\\.venv")

INFODENT_CENTRAL = os.getenv("infodent.central", "")
INFODENT = os.getenv("infodent", "")
