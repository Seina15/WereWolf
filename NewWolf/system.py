import role
import player
import random

class BaseSystem():
    """
    ゲーム内の情報を管理するクラス
    """
    def __init__(self)->None:
        """
        初期化用関数
        """
        self.phase = None
        self.player_num = 9
        self.players = []
        self.you = None
        self.coming_out_status = []

        
        #キー：キャラ名
        #値：[0] = 役職名, [1] = 役職インスタンス
        self.chara_roles = {}
        # キャラ名
        self.name = ["旅人", "鶏", "製図家", "石工", "羊飼い", "商人", "豚", "アイアンゴーレム", "クリーパー"]
        # 役職の定義
        self.role_names = ["占い師", "霊媒師", "狂人", "人狼", "狩人"] + ["村人"] * 4

        # {'旅人': {'占い師': <role.Seer object at 0x000002A20D3670E0>, 'player_type': 'pc'}
        self.player_info = {}
    
    def start_game(self)->None:
        """
        ゲーム開始時に呼ぶ出される初期化用の関数
        """
    
        # 役職のリストをシャッフル
        random.shuffle(self.role_names)

        # chara_roles[名前] = 役職名, Roleのインスタンス 
        for i, role_name in enumerate(self.role_names):
            match role_name:
                case "人狼":
                    self.chara_roles[self.name[i]] = role_name, role.WereWolf()
                case "霊媒師":
                    self.chara_roles[self.name[i]] = role_name, role.Medium()
                case "占い師":
                    self.chara_roles[self.name[i]] = role_name, role.Seer()
                case "狩人":
                    self.chara_roles[self.name[i]] = role_name, role.BodyGuard()
                case "狂人":
                    self.chara_roles[self.name[i]] = role_name, role.Madder()
                case "村人":
                    self.chara_roles[self.name[i]] = role_name, role.Villager()
        

        copy_names = self.name.copy()

        # PCに関する処理
        pc_player = player.PC()
        pc_name = "旅人"
        self.players.append((pc_name, pc_player))
        copy_names.remove(pc_name)

        # 残りのプレイヤーを CPU として処理
        for name in copy_names:
            cpu_player = player.CPU()
            self.players.append((name, cpu_player))  # (キャラ名, CPUプレイヤー) を追加

        # 各プレイヤーに役職を割り当てる
        for chara_name, p in self.players:
            p.role, p.role_instance = self.chara_roles[chara_name]  # 役職を割り当て
            p.name = chara_name
            print(f"{p.chara_type}({chara_name}): {p.role}")
        
        # 各プレイヤーの情報をまとめる辞書を作成
        for chara_name, p in self.players:
            self.player_info[chara_name] = {"Role":(p.role, p.role_instance), "PlayerType": p.chara_type }  
        
        self.you = self.player_info["旅人"]["Role"][0]
    
    def coming_out(self):
        for name in self.name:
            co = player_info[name].coming_out()
            self.coming_out_status.append()
            if co:
                print(f"{name}は自分が{co}だとCOした。")
        
        for name in self.name:
            # 偽COがあった場合、本物が出る
            if player_info[name].true_role in self.coming_out_status.value():
                player_info[name].trusts
                player.second_co(name, player_info[name].true_role)





    def talking_each_other(self, me:str, you:str) -> str:
        """
        議論会話に関する関数
        """
        me = self.chara_roles[me]
        you = self.chara_roles[you]
    
    def update(self):
        self.table = {"phase":self.phase, "player_num":self.player_num, "chara_role":self.chara_roles}



        

        
