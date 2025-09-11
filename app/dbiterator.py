class DBIterator:

    def GetObject(self, IdObject: int):
        return None
    
    def GetObjects(self, list: list):
        return []

    def GetModifiedObjects(self, sdate, fdate):
        return []

    def GetDocuments(self, sdate, fdate):
        return []
    
class DBObject:
    def __init__(self, IdObject: int):
        print("")
