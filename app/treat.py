from dbiterator import DBObject, DBIterator

class TreatIterator(DBIterator):

    def GetObject(self, IdObject: int):
        return None
    
class TreatObject(DBObject):
    def __init__(self, IdObject: int):
        print("")