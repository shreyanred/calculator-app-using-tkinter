class logger:
    def log_info(self, message):
        return f"[INFO] {message}"
    
class DatabaseConnector:
    def connect(self):
        return "Connected to SQL DataBase."
    
class OrderService:
    def __init__(self):
        #creating composite object
        self.logger = logger()
        self.db_connector = DatabaseConnector()

    def process_order(self, order_id):
        log_msg_1 = self.logger.log_info(f"processing order {order_id}")
        db_msg = self.db_connector.connect()

        self.status = "Processing"

        log_msg_2 = self.logger.log_info("order Processed Successfully.")

        return f"--- Order Service Report---\n{log_msg_1}\n{db_msg}\n{log_msg_2}"
    
service = OrderService()
print(service.process_order(5501))


