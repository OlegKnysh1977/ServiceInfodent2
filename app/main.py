import os
from dotenv import load_dotenv
from application import Application

if __name__ == "__main__":
    
    env_path = os.path.join(os.path.dirname(__file__), '.env')
    load_dotenv(env_path)

    app = Application()
    app.print()
