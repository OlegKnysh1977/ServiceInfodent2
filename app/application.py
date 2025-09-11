import os

class Application:

    def __init__(self):
        
        self.InfodentCentral = os.getenv("infodent.central", "")

    def print(self):
        print(self.InfodentCentral)
