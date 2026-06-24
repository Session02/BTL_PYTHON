from abc import abstractmethod
from book import Asset
class Person(Asset):
    def __init__(self, person_id: str, name: str):
        self.id = person_id
        self.name = name

    @abstractmethod
    def show_info(self):
        pass

class Student(Person):
    def __init__(self, student_id: str, name: str, class_name: str):
        super().__init__(student_id, name)
        self.class_name = class_name

    def show_info(self):
        print(f"{self.id} | {self.name} | {self.class_name}")