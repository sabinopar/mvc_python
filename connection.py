class Connection:
    # memorizza connessione istanza.
    __instance = None
    __conn = None

    @staticmethod
    def getConnectionInstance():
        """ Static access method. """
        if Connection.__instance == None:
            Connection()
        return Connection.__conn

    def __init__(self, conn):
        """ Virtually private constructor. """
        if Connection.__instance != None:
            raise Exception("This class is a singleton!")
        else:
            Connection.__instance = self
            Connection.__conn = conn
