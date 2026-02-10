from Ex_Observer.Observer.notification_alert_observer import NotificationAlertObserver
from Ex_Observer.Observable.stocks_observable import StocksObservable

class MobileNotificationAlertObserver(NotificationAlertObserver):

    def __init__(self, emailId , observerable : StocksObservable ):
        super().__init__()
        self.userName = emailId
        self.observer = observerable
    # We have to send the notification the user once they click notify me when product is back in stock
    def update(self):
        self.sendMsg(username=self.userName)

    def sendMsg(self , username) -> None:
        print(f"Sent to mobile, Iphone back in stock for {username}")