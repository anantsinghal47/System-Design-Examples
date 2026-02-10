from Ex_Observer.Observer.notification_alert_observer import NotificationAlertObserver
from Ex_Observer.Observable.stocks_observable import StocksObservable

class EmailNotificationAlert:

    def __init__(self, emailId, observerable: StocksObservable):
        super().__init__()
        self.emailId = emailId
        self.observer = observerable

    def update(self):
        self.sendEmail(emailId=self.emailId)

    def sendEmail(self , emailId) -> None:
        print(f"Sent via email, Iphone back in stock for {emailId}")