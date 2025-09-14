import system

class Player():
    def __init__(self, chara:str):
        """
        初期化用の関数
        """
        self.chara_type = chara # CPU or PC
        self.trusts = {}
        self.name = None
        self.true_role = None
        self.co_role = None


    def coming_out(self):
        """
        カミングアウトに関する関数
        引数 role：本来の役職名
        """
        if self.chara_type == "pc":
            pass
        else:
            if role == "狂人":
                pass
                


class CPU(Player):
    """
    CPUに関するクラス
    """
    def __init__(self):
        super().__init__("cpu")


class PC(Player):
    """
    プレイキャラに関するクラス
    """
    def __init__(self):
        super().__init__("pc")
    

def second_co(co_status:list, players:list):
    """
    2回目のCOをする関数
    引数 co_status：COの状況
    """


