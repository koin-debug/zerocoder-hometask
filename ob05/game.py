"""
Ловец падающих предметов — игра на pygame.

Архитектура (4 класса + главный цикл):
  FallingObject  — базовый класс: позиция, хитбокс Rect, скорость, update(), draw()
    ├── GoodItem   — полезный предмет (+10 очков), рисуется зелёным кругом
    └── BadItem    — опасный предмет (-1 жизнь), рисуется красным кругом с крестом
  Player          — корзина/платформа: Rect, скорость, движение, отрисовка
  Game            — окно, clock, списки объектов, счёт, жизни, состояния,
                    спавн, коллизии, рост сложности, главный цикл

Чтобы добавить новый тип предмета:
  1) Создай подкласс FallingObject (например, `BonusItem`).
  2) Переопредели `on_catch(game)` — что происходит при подборе.
  3) Переопредели `draw(screen)` — свой внешний вид.
  4) Добавь его в `Game.spawn_item()` в список вариантов (tuple с весами).
  Главный цикл `Game.update()` и `Game.handle_collision()` не трогаются.
"""

import random
from abc import ABC, abstractmethod

import pygame

# ──────────────────────────────────────────────
# Константы
# ──────────────────────────────────────────────
SCREEN_WIDTH: int = 800
SCREEN_HEIGHT: int = 600
FPS: int = 60

PLAYER_WIDTH: int = 100
PLAYER_HEIGHT: int = 20
PLAYER_SPEED: int = 7

GOOD_ITEM_RADIUS: int = 14
BAD_ITEM_RADIUS: int = 14
ITEM_BASE_SPEED: int = 3

MAX_LIVES: int = 3
POINTS_PER_GOOD: int = 10

SPAWN_INTERVAL_BASE: int = 60          # кадров между спавнами (при 60 FPS ≈ 1 сек)
SPAWN_INTERVAL_MIN: int = 20           # минимальный интервал при максимальной сложности

DIFFICULTY_STEP: int = 50            # каждые N очков — рост сложности


# ──────────────────────────────────────────────
# Базовый класс падающего объекта
# ──────────────────────────────────────────────
class FallingObject(ABC):
    """Абстрактный базовый класс для всех падающих предметов."""

    def __init__(self, x: float, y: float, speed: int, radius: int) -> None:
        self.x = x
        self.y = y
        self.speed = speed
        self.radius = radius
        # Хитбокс — квадрат, описывающий круг (для коллизий)
        self.rect = pygame.Rect(
            int(x - radius), int(y - radius),
            radius * 2, radius * 2
        )
        self.alive = True  # False → удалить из списка

    @abstractmethod
    def on_catch(self, game: "Game") -> None:
        """Вызывается, когда предмет пойман платформой."""

    @abstractmethod
    def draw(self, screen: "pygame.Surface") -> None:
        """Отрисовка предмета на поверхности."""

    def update(self) -> None:
        """Сдвиг вниз на speed пикселей за кадр."""
        self.y += self.speed
        self.rect.y = int(self.y - self.radius)
        # Если ушёл за дно — помечаем как «упал мимо»
        if self.y - self.radius > SCREEN_HEIGHT:
            self.alive = False

    # ── Вспомогательные методы для коллизий ──
    def collides_with(self, player_rect: pygame.Rect) -> bool:
        """Проверка пересечения хитбокса с платформой."""
        return self.rect.colliderect(player_rect)


# ──────────────────────────────────────────────
# Подклассы предметов
# ──────────────────────────────────────────────
class GoodItem(FallingObject):
    """Полезный предмет — монета / капля (+10 очков)."""

    COLOR = (50, 205, 50)          # lime green
    INNER_COLOR = (144, 238, 144)  # light green

    def __init__(self, x: float, y: float, speed: int) -> None:
        super().__init__(x, y, speed, GOOD_ITEM_RADIUS)

    def on_catch(self, game: "Game") -> None:
        game.score += POINTS_PER_GOOD

    def draw(self, screen: "pygame.Surface") -> None:
        pygame.draw.circle(screen, self.COLOR,
                           (int(self.x), int(self.y)), self.radius)
        pygame.draw.circle(screen, self.INNER_COLOR,
                           (int(self.x), int(self.y)), self.radius - 4)


class BadItem(FallingObject):
    """Опасный предмет — бомба / шип (-1 жизнь)."""

    COLOR = (220, 20, 60)          # crimson
    CROSS_COLOR = (255, 255, 255)  # белый крест

    def __init__(self, x: float, y: float, speed: int) -> None:
        super().__init__(x, y, speed, BAD_ITEM_RADIUS)

    def on_catch(self, game: "Game") -> None:
        game.lives = max(game.lives - 1, 0)

    def draw(self, screen: "pygame.Surface") -> None:
        pygame.draw.circle(screen, self.COLOR,
                           (int(self.x), int(self.y)), self.radius)
        # Рисуем крестик поверх
        s = self.radius // 2
        pygame.draw.line(screen, self.CROSS_COLOR,
                         (int(self.x - s), int(self.y - s)),
                         (int(self.x + s), int(self.y + s)), 2)
        pygame.draw.line(screen, self.CROSS_COLOR,
                         (int(self.x + s), int(self.y - s)),
                         (int(self.x - s), int(self.y + s)), 2)


# ──────────────────────────────────────────────
# Класс игрока (платформа / корзина)
# ──────────────────────────────────────────────
class Player:
    """Платформа, управляемая клавишами A/D или ←/→."""

    def __init__(self) -> None:
        self.width = PLAYER_WIDTH
        self.height = PLAYER_HEIGHT
        # Центр экрана по X, близко к низу
        self.rect = pygame.Rect(
            SCREEN_WIDTH // 2 - self.width // 2,
            SCREEN_HEIGHT - self.height - 20,
            self.width,
            self.height,
        )

    def move(self, left_pressed: bool, right_pressed: bool) -> None:
        """Сдвиг с удержанием границ экрана."""
        if left_pressed:
            self.rect.x -= PLAYER_SPEED
        if right_pressed:
            self.rect.x += PLAYER_SPEED
        # Ограничение по горизонтали
        self.rect.left = max(self.rect.left, 0)
        self.rect.right = min(self.rect.right, SCREEN_WIDTH)

    def draw(self, screen: "pygame.Surface") -> None:
        """Отрисовка платформы (прямоугольник)."""
        pygame.draw.rect(screen, (70, 130, 180), self.rect)
        # Обводка
        pygame.draw.rect(screen, (30, 80, 130), self.rect, 2)


# ──────────────────────────────────────────────
# Класс управления игрой
# ──────────────────────────────────────────────
class Game:
    """Центральный контроллер: состояния, спавн, коллизии, отрисовка UI."""

    def __init__(self) -> None:
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Ловец падающих предметов")
        self.clock = pygame.time.Clock()

        self.font = pygame.font.Font(None, 36)
        self.font_large = pygame.font.Font(None, 72)

        self.player = Player()

        self.score: int = 0
        self.lives: int = MAX_LIVES

        self.items: list = []
        self.spawn_timer: int = 0
        self.spawn_interval: int = SPAWN_INTERVAL_BASE

        self.state: str = "playing"  # "playing" | "game_over"

    # ── Спавн ──

    def _get_difficulty_factor(self) -> float:
        """Коэффициент сложности: растёт каждые DIFFICULTY_STEP очков."""
        return 1.0 + self.score // DIFFICULTY_STEP

    def spawn_item(self) -> None:
        """Создаёт новый предмет (хороший / плохой) в случайной позиции."""
        x = random.randint(GOOD_ITEM_RADIUS, SCREEN_WIDTH - GOOD_ITEM_RADIUS)
        y = -GOOD_ITEM_RADIUS  # чуть выше видимой области

        difficulty = self._get_difficulty_factor()
        speed = int(ITEM_BASE_SPEED * min(difficulty * 0.15 + 0.85, 2.5))

        # 70 % — хороший, 30 % — плохой (можно менять)
        if random.random() < 0.7:
            item = GoodItem(x, y, speed)
        else:
            item = BadItem(x, y, speed)

        self.items.append(item)

    # ── Обновление ──

    def update(self) -> None:
        """Один кадр основного цикла (состояние playing)."""
        if self.state != "playing":
            return

        # Движение платформы
        keys = pygame.key.get_pressed()
        self.player.move(keys[pygame.K_a] or keys[pygame.K_LEFT],
                         keys[pygame.K_d] or keys[pygame.K_RIGHT])

        # Спавн по таймеру
        self.spawn_interval = max(
            SPAWN_INTERVAL_MIN,
            SPAWN_INTERVAL_BASE - (self.score // DIFFICULTY_STEP) * 3,
        )
        self.spawn_timer += 1
        if self.spawn_timer >= self.spawn_interval:
            self.spawn_timer = 0
            self.spawn_item()

        # Обновление предметов
        for item in self.items:
            item.update()

        # Коллизии: предмет ↔ платформа
        player_rect = self.player.rect
        for item in self.items:
            if item.alive and item.collides_with(player_rect):
                item.alive = False
                item.on_catch(self)

        # Удаление мёртвых / ушедших за экран (in-place, без нового списка)
        self.items[:] = [i for i in self.items if i.alive]

        # Проверка конца игры
        if self.lives <= 0:
            self.state = "game_over"

    # ── Отрисовка ──

    def draw(self) -> None:
        """Отрисовка всего кадра."""
        self.screen.fill((20, 20, 35))  # тёмно-синий фон

        # Предметы
        for item in self.items:
            item.draw(self.screen)

        # Платформа
        self.player.draw(self.screen)

        # HUD: счёт и жизни
        score_text = self.font.render(f"Счёт: {self.score}", True, (255, 255, 255))
        lives_text = self.font.render(f"Жизни: {self.lives}", True, (255, 255, 255))
        self.screen.blit(score_text, (15, 10))
        self.screen.blit(lives_text, (15, 50))

        # Game Over
        if self.state == "game_over":
            # Полупрозрачный оверлей
            overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
            overlay.set_alpha(160)
            overlay.fill((0, 0, 0))
            self.screen.blit(overlay, (0, 0))

            go_text = self.font_large.render("ИГРА ОКОНЧЕНА", True, (220, 20, 60))
            score_text = self.font.render(
                f"Ваш счёт: {self.score}", True, (255, 255, 255)
            )
            restart_text = self.font.render(
                "Нажмите R для перезапуска", True, (180, 180, 180)
            )

            # Центрирование
            go_rect = go_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 60))
            score_rect = score_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 10))
            restart_rect = restart_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 70))

            self.screen.blit(go_text, go_rect)
            self.screen.blit(score_text, score_rect)
            self.screen.blit(restart_text, restart_rect)

        pygame.display.flip()

    # ── Перезапуск ──

    def restart(self) -> None:
        """Сброс состояния к начальному."""
        self.score = 0
        self.lives = MAX_LIVES
        self.items.clear()
        self.spawn_timer = 0
        self.state = "playing"
        self.player.rect.x = SCREEN_WIDTH // 2 - PLAYER_WIDTH // 2

    # ── Главный цикл ──

    def run(self) -> None:
        """Основной игровой цикл."""
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

                if event.type == pygame.KEYDOWN and event.key == pygame.K_r and self.state == "game_over":
                    self.restart()

            self.update()
            self.draw()
            self.clock.tick(FPS)

        pygame.quit()


# ──────────────────────────────────────────────
# Точка входа
# ──────────────────────────────────────────────
if __name__ == "__main__":
    pygame.init()
    game = Game()
    game.run()
