from Ex_Observer.Observable.iphone_stocks_impl import IphoneStocksImpl
from Ex_Observer.Observer.notification_alert_observer import NotificationAlertObserver
from Ex_Observer.Observer.email_notification_alert_observer import EmailNotificationAlert
from Ex_Observer.Observer.mobile_notification_alert_observer import MobileNotificationAlertObserver

if __name__ == "__main__":
    # Instantiate IphoneStocksImpl
    iphone_stock_observable = IphoneStocksImpl()

    # Create two observers: one for email and one for mobile
    email_observer = EmailNotificationAlert("asin1117" , iphone_stock_observable)
    mobile_observer = MobileNotificationAlertObserver("anant_singhal47@gmail.com" , iphone_stock_observable)

    # Add observers to the observable
    iphone_stock_observable.add(email_observer)
    iphone_stock_observable.add(mobile_observer)

    
    # Notify subscribers
    print("setting stock to 20, intial 0")
    iphone_stock_observable.setStockCount(20)
    print("-------")

    print("setting stock to 100")
    iphone_stock_observable.setStockCount(110)
    print("-------")

    print("making stock back to zero")
    iphone_stock_observable.makeIphoneStockEmpty()
    print("-------")

    print("setting stock to 50")
    iphone_stock_observable.setStockCount(50)
    print("-------")

