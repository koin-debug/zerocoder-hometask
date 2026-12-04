import random
from abc import ABC, abstractmethod


class Weapon(ABC):
    @abstractmethod
    def attack(self, target: str) -> None:
        pass

class Fighter:
    def __init__(self, name: str, weapon: Weapon) -> None:
        self.name = name
        self._weapon = weapon

    def attack(self, target: Monster) -> None:  # noqa: F821
        print(f"{self.name} атакует {target.name} с помощью {self._weapon.name}.")
        self._weapon.attack(target.name)

    def change_weapon(self, new_weapon: Weapon) -> None:
        if not isinstance(new_weapon, Weapon):
            raise TypeError("Можно использовать только объекты класса Weapon")
        self._weapon = new_weapon
        print(f"{self.name} сменил оружие на {new_weapon.name}.")

class Monster:
    def __init__(self, name: str) -> None:
        self.name = name

    def roar(self) -> None:
        print(f"{self.name} рычит!")

class Sword(Weapon):
    def __init__(self) -> None:
        self.name = "Меч"

    def attack(self, target: str) -> None:
        print(f"{self.name} наносит удар по {target}!")

class Bow(Weapon):
    def __init__(self) -> None:
        self.name = "Лук"

    def attack(self, target: str) -> None:
        print(f"{self.name} стреляет в {target}!")

class Pike(Weapon):
    def __init__(self) -> None:
        self.name = "Копьё"

    def attack(self, target: str) -> None:
        print(f"{self.name} пронзает {target}!")

def battle(fighter: Fighter, monster: Monster) -> None:
    print(f"Битва начинается между {fighter.name} и {monster.name}!")
    fighter.attack(monster)
    monster.roar()
    print(f"Битва между {fighter.name} и {monster.name} закончилась! Победа за {random.choice([fighter.name, monster.name])}!")

if __name__ == "__main__":    
    fighter1 = Fighter("Рыцарь", Sword())
    monster1 = Monster("Дракон")
    battle(fighter1, monster1)
    fighter1.change_weapon(Pike())
    battle(fighter1, monster1)




