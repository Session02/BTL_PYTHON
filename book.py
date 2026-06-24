from abc import ABC, abstractmethod

class Asset(ABC):
    @abstractmethod
    def show_info(self):
        pass

class Book(Asset):
    def __init__(self, book_id: str, title: str, author: str, quantity: int):
        self.id = book_id
        self.title = title
        self.author = author
        if quantity < 0:
            raise ValueError("Số lượng không được âm!")
        self.__quantity = quantity 

    @property
    def quantity(self) -> int:
        return self.__quantity
    
    @quantity.setter
    def quantity(self, value: int):
        if value < 0:
            raise ValueError("Số lượng không được giảm xuống dưới 0!")
        self.__quantity = value

    def show_info(self):
        print(f"{self.id} | {self.title} | {self.author} | {self.quantity}")