import os

from treat import TreatIterator, TreatObject

class Application:

    def __init__(self):
        self.InfodentCentral = os.getenv("infodent.central", "")

    def test(self):
        treatobj = TreatObject(1)

        print(self.InfodentCentral)
