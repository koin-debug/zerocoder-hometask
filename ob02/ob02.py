class User:
    def __init__(self, id, username, role = "user") -> None:
        self.__id = id
        self.__username = username
        self.__role = role

    def get_id(self) -> int:
        return self.__id

    def get_username(self) -> str:
        return self.__username

    def get_role(self) -> str:
        return self.__role

    def set_username(self, username: str) -> None:
        if not username or not username.strip():
            raise ValueError("Имя пользователя не может быть пустым")
        self.__username = username.strip()

    def __repr__(self) -> str:
        return f"User(id={self.__id}, username='{self.__username}', role='{self.__role}')"

class Admin(User):
    def __init__(self, id: int, username: str) -> None:
        super().__init__(id, username, role = "admin")
        self.__users: list[User] = []

    def add_user(self, user: User) -> bool:
        if not isinstance(user, User):
            raise TypeError("Можно добавлять только объекты класса User")
        if any(u.get_id() == user.get_id() for u in self.__users):
            return False  # Пользователь с таким ID уже существует
        self.__users.append(user)
        return True

    def remove_user(self, target) -> bool:
        if isinstance(target, User):
            target_id = target.get_id()
        else:
            target_id = target  # предполагаем, что target - это ID пользователя
        for u in self.__users:
            if u.get_id() == target_id:
                self.__users.remove(u)
                return True
        return False  # Пользователь не найден  

    def list_users(self):
        return self.__users.copy()


