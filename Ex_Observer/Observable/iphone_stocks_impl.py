from typing import List
from Ex_Observer.Observer.notification_alert_observer import NotificationAlertObserver
from Ex_Observer.Observable.stocks_observable import StocksObservable

class IphoneStocksImpl(StocksObservable):
    def __init__(self):
       super().__init__()
       self.observerList : List[NotificationAlertObserver] = []
       self.stockCount = 0


    def add(self, observer: NotificationAlertObserver) -> None:
        self.observerList.append(observer)

    
    def remove(self, observer: NotificationAlertObserver) -> None:
        self.observerList.remove(observer)
    

    def notifySubscribers(self) -> None:
        for observer in self.observerList:
            observer.update()

    
    def getStockCount(self) -> int:
        return self.stockCount

    def makeIphoneStockEmpty(self) -> None:
        self.stockCount = 0
        print("Product out of stock")

    def setStockCount(self, stockCount: int) -> None:
        if self.stockCount == 0:
            self.notifySubscribers()
        else:
            print("No update on observers, stock > 0")    
        self.stockCount += stockCount
    