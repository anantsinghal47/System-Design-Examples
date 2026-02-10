from abc import ABC, abstractmethod
from Ex_Observer.Observer.notification_alert_observer import NotificationAlertObserver
from typing import Any

class StocksObservable(ABC):
    @abstractmethod
    def add(self, observer: NotificationAlertObserver) -> None:
        pass

    @abstractmethod
    def remove(self, observer: NotificationAlertObserver) -> None:
        pass
    
    @abstractmethod
    def notifySubscribers(self) -> None:
        pass

    @abstractmethod
    def getStockCount(self) -> int:
        pass

    @abstractmethod
    def setStockCount(self, stockCount: int) -> None:
        pass