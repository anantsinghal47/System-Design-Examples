from abc import ABC, abstractmethod
import string

class NotificationAlertObserver(ABC):

    @abstractmethod
    def update(self):
        pass