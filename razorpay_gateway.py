class Logging:
    def log(self, message):
        print(f"[Log] {message}")

class PaymentProcessor(Logging, StripWay):
    def process_payment(self, amount):
        self.log("Initializing Payment")
        self.connect()