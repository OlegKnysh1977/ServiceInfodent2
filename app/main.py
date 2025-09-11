import os

from config import INFODENT_CENTRAL
from config import INFODENT

# if __name__ == "__main__":
#     print(INFODENT_CENTRAL)
#     print(INFODENT)

env_path = os.path.join(os.path.dirname(__file__), '.env')
print(env_path)
