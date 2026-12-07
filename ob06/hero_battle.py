class Hero:
    def __init__(self, name: str, health: int = 100, attack_power: int = 20) -> None:
        self.name = name
        self.health = health
        self.attack_power = attack_power

    def attack(self, other: "Hero") -> None:
        """Атакует другого героя, уменьшая его здоровье на величину своей силы удара."""
        if not isinstance(other, Hero):
            raise TypeError("Атаковать можно только экземпляр класса Hero")

        other.health = max(0, other.health - self.attack_power)

    def is_alive(self) -> bool:
        """Возвращает True, если здоровье героя больше 0, иначе False."""
        return self.health > 0


class Game:
    def __init__(self, player: Hero, computer: Hero) -> None:
        self.player = player
        self.computer = computer

    def start(self) -> None:
        """Запускает пошаговую битву до победы одного из героев."""
        print(f"=== Битва начинается: {self.player.name} против {self.computer.name}! ===\n")
        round_num = 1

        while self.player.is_alive() and self.computer.is_alive():
            print(f"--- Раунд {round_num} ---")

            # Ход игрока
            self.player.attack(self.computer)
            print(
                f"{self.player.name} атакует {self.computer.name} "
                f"(урон: {self.player.attack_power}). "
                f"Здоровье {self.computer.name}: {self.computer.health}"
            )
            if not self.computer.is_alive():
                break

            # Ход компьютера
            self.computer.attack(self.player)
            print(
                f"{self.computer.name} атакует {self.player.name} "
                f"(урон: {self.computer.attack_power}). "
                f"Здоровье {self.player.name}: {self.player.health}"
            )

            print()
            round_num += 1

        winner = self.player if self.player.is_alive() else self.computer
        print(f"\n=== Битва окончена! Победитель: {winner.name}! ===")


if __name__ == "__main__":
    player_name = input("Введите имя вашего героя: ").strip() or "Рыцарь"

    player_hero = Hero(name=player_name, health=100, attack_power=20)
    computer_hero = Hero(name="Тёмный маг", health=100, attack_power=20)

    game = Game(player=player_hero, computer=computer_hero)
    game.start()