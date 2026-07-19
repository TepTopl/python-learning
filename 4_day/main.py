from abc import ABC, abstractmethod

class DatabaseConnector(ABC): 

    @abstractmethod
    def connect(self):
        pass

    @abstractmethod
    def disconnect(self):
        pass

    @abstractmethod
    def execute_query(self, query: str):
        pass


class PostgresConnector(DatabaseConnector):
    def __init__(self, host, port):
        self.host = host
        self.port = port

    def connect(self):
        pass

        
    def disconnect(self):
        pass

      
    def execute_query(self, query: str):
        self.query = query
        print(query)

db = PostgresConnector("localhost", 5432)
db.connect()
db.execute_query("SELECT * FROM users;")
db.disconnect()


class LoggingMixin():


    def log(self, message: str):
        self.message = message
        print (f"[LOG]: {message}")


class MockConnector(LoggingMixin, DatabaseConnector):
    def connect(self):
        pass

    def disconnect(self):
        pass

    def execute_query(self, query: str):
        self.log(f"Выполняю фиктивный запрос: {query}")
        print("Query executed (mock)")

p = MockConnector()

p.execute_query("Ghbdtn")
print(MockConnector.__mro__)