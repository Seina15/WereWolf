class Role():
    def __init__(self, role:str):
        self.role = role


class Seer(Role):
    def __init__(self):
        super().__init__("seer")


class Medium(Role):
    def __init__(self):
        super().__init__("medium")


class BodyGuard(Role):
    def __init__(self):
        super().__init__("bodyguard")


class Villager(Role):
    def __init__(self):
        super().__init__("villager")


class WereWolf(Role):
    def __init__(self):
        super().__init__("werewolf")

class Madder(Role):
    def __init__(self):
        super().__init__("madder")


