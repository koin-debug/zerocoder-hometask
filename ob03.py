import pickle
from pathlib import Path


class Animal:
    def __init__(self, name: str, age: int) -> None:
        self.name = name
        self.age = age

    def make_sound(self) -> None:
        raise NotImplementedError("Подклассы должны реализовать метод make_sound().")

    def eat(self) -> None:
        print(f"{self.name} кушает")

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(name={self.name!r}, age={self.age})"


class Bird(Animal):
    def __init__(self, name: str, age: int, wing_span: float) -> None:
        super().__init__(name, age)
        self.wing_span = wing_span

    def make_sound(self) -> None:
        print(f"{self.name} чирикает")

    def fly(self) -> None:
        print(f"{self.name} летает с размахом крыльев {self.wing_span} м.")


class Mammal(Animal):
    def __init__(self, name: str, age: int, fur_color: str) -> None:
        super().__init__(name, age)
        self.fur_color = fur_color

    def make_sound(self) -> None:
        print(f"{self.name} рычит")

    def walk(self) -> None:
        print(f"{self.name} идёт на четырёх лапах.")


class Reptile(Animal):
    def __init__(self, name: str, age: int, scale_type: str) -> None:
        super().__init__(name, age)
        self.scale_type = scale_type

    def make_sound(self) -> None:
        print(f"{self.name} шипит")

    def crawl(self) -> None:
        print(f"{self.name} ползает с типом чешуи {self.scale_type}.")


def animal_sound(animals: list[Animal]) -> None:
    """Вызывает make_sound() для каждого животного из списка."""
    for animal in animals:
        animal.make_sound()


class Worker:
    def __init__(self, name: str) -> None:
        self.name = name

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(name={self.name!r})"


class Zookeeper(Worker):
    def feed_animal(self, animal: Animal) -> None:
        if not isinstance(animal, Animal):
            raise TypeError("Можно кормить только объекты класса Animal")
        print(f"Смотритель {self.name} кормит {animal.name}:")
        animal.eat()


class Veterinarian(Worker):
    def heal_animal(self, animal: Animal) -> None:
        if not isinstance(animal, Animal):
            raise TypeError("Можно лечить только объекты класса Animal")
        print(f"Ветеринар {self.name} лечит {animal.name}")


class Zoo:
    """Композиция: зоопарк владеет списками своих животных и сотрудников."""

    def __init__(self) -> None:
        self._animals: list[Animal] = []
        self._workers: list[Worker] = []

    def add_animal(self, animal: Animal) -> None:
        if not isinstance(animal, Animal):
            raise TypeError("Можно добавлять только объекты класса Animal")
        self._animals.append(animal)

    def list_animals(self) -> list[Animal]:
        return self._animals.copy()

    def add_worker(self, worker: Worker) -> None:
        if not isinstance(worker, Worker):
            raise TypeError("Можно добавлять только объекты класса Worker")
        self._workers.append(worker)

    def list_workers(self) -> list[Worker]:
        return self._workers.copy()


def save_zoo(zoo: Zoo, filename: str) -> None:
    with open(filename, "wb") as f:
        pickle.dump(zoo, f)


def load_zoo(filename: str) -> Zoo:
    path = Path(filename)
    if not path.exists():
        return Zoo()
    with open(path, "rb") as f:
        loaded = pickle.load(f)
    if not isinstance(loaded, Zoo):
        raise TypeError("Файл не содержит объект Zoo")
    return loaded


if __name__ == "__main__":
    zoo = Zoo()

    bird = Bird("Синица", 2, 0.3)
    mammal = Mammal("Лев", 5, "Золотистый")
    reptile = Reptile("Змея", 3, "Гладкая")

    for item in (bird, mammal, reptile):
        zoo.add_animal(item)

    keeper = Zookeeper("Иван")
    vet = Veterinarian("Ольга")
    zoo.add_worker(keeper)
    zoo.add_worker(vet)

    animal_sound(zoo.list_animals())
    keeper.feed_animal(mammal)
    vet.heal_animal(bird)

    save_zoo(zoo, "zoo_state.pkl")
    restored_zoo = load_zoo("zoo_state.pkl")
    print("Загруженные животные:", restored_zoo.list_animals())
    print("Загруженные сотрудники:", restored_zoo.list_workers())