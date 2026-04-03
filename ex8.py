class Notifier:
    def send(self, message):
        raise NotImplementedError("Subclasses must implement the send method")

class EmailMixin:
    def send_email(self, message):
        print(f"[Email sent] {message}")

class SMSMixin:
    def send_sms(self, message):
        print(f"[SMS sent] {message}")

class SmartNotifier(Notifier, EmailMixin, SMSMixin):
    def send(self, message, channel="email"):
        if channel.lower() == "email":
            self.send_email(message)
        elif channel.lower() == "sms":
            self.send_sms(message)
        else:
            print(f"Unsupported channel: {channel}")

class StandardNotifier(Notifier):
    def send(self, message):
        print(f"[Standard Notification sent] {message}")

def broadcast_message(notifiers_list, message):
    for notifier in notifiers_list:
        if isinstance(notifier, SmartNotifier):
            notifier.send(message, channel="sms") 
        else:
            notifier.send(message)

smart_notif = SmartNotifier()
standard_notif = StandardNotifier()

broadcast_message([smart_notif, standard_notif], "System update scheduled at 2 AM.")