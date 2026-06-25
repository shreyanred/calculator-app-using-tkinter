class Notifier:
    def send(self, message):
        raise NotImplementedError("Subclasses must implement send method.")
    
class EmailNotifier(Notifier):
    def send (self, message):
        print("Email sent", message)
class SMSNotifier(Notifier):
    def send(self, message):
        print("SMS Sent", message)
Notifications = [EmailNotifier(), SMSNotifier()]

for notifier in Notifications:
    notifier.send("Alert.")