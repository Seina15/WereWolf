import sys
import pygame as pg
from pygame.locals import *
import pygame.mixer
import random
from collections import Counter

# 画面サイズとフォント設定
WIDTH, HEIGHT = 1080, 760
FONT = "font/JF-Dot-MPlusS10.ttf"
FONT_B = "font/JF-Dot-MPlusS10B.ttf"

# 色の設定
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0,85,46)

#音楽
class MusicManager:
    def __init__(self):
        """
        音楽管理クラスの初期化
        """
        pg.mixer.init()  # ミキサーを初期化
        self.current_music = None  # 現在再生中の音楽ファイル

    def play(self, file, loop=-1):
        """
        音楽を再生する関数
        引数
        file: 再生する音楽ファイルのパス
        loop: ループ回数 (-1で無限ループ)
        """
        if self.current_music != file:  # 違う音楽が再生されている場合のみ切り替える
            pg.mixer.music.stop()
            try:
                pg.mixer.music.load(file)
                pg.mixer.music.play(loop)
                self.current_music = file
            except pg.error as e:
                print(f"再生エラーが発生しました {file}: {e}")

    def stop(self):
        """
        音楽を停止する関数
        """
        pg.mixer.music.stop()
        self.current_music = None


#タイトル画面
class Title(pg.sprite.Sprite):
    """
    タイトル画面を管理するクラス
    """
    def __init__(self, font, font2, music_manager, select_sound, done ,role):
        """
        引数:
        font: メニューのフォント
        font2: タイトル文字のフォント
        music_manager: 音楽管理クラスのインスタンス
        select_sound: メニュー選択時の音
        done: メニュー決定時の音
        """
        self.font = font
        self.font2 = font2
        self.music_manager = music_manager
        self.select_sound = select_sound
        self.done_sound = done
        self.bg_img = pg.image.load("images/title.png") # タイトル画面
        self.sign = pg.transform.rotozoom(pg.image.load(f"images/sign.png"), 0, 1.15) # 看板
        self.mini_bird = pg.transform.rotozoom(pg.image.load(f"images/baby_bird.png"), -2, 1) # 鳥
        self.steve = pg.transform.rotozoom(pg.image.load(f"images/steve.png"), 0, 1.3) # スティーブ
        self.witch = pg.transform.rotozoom(pg.image.load(f"images/witch.png"), 0, 2.4) # 魔女
        self.title_select = ["はじめる", "そうさせつめい", "せってい"]
        self.select = 0  # 現在選択中のインデックス
        self.role = role

    def event(self, event):
        """
        イベント処理
        引数:
        event: キーイベントの取得
        """

        if event.type == KEYDOWN:

            if event.key == K_UP:
                self.select = (self.select - 1) % len(self.title_select)
                self.select_sound.play(1)
            elif event.key == K_DOWN:
                self.select = (self.select + 1) % len(self.title_select)
                self.select_sound.play(1)
            elif event.key == K_RETURN:
                self.done_sound.play(1)
                return self.select
        return None

    def update(self, screen):
        """
        タイトル画面の描画を更新
        引数:
        screen: 描画対象のSurface
        role : プレイヤーの役割
        """
        #背景オブジェクト
        screen.blit(self.bg_img, [0, 0])  # 背景
        screen.blit(self.sign, [260, 380])  # 看板
        screen.blit(self.mini_bird, [60, 445])  # にわとり
        
        if self.role == "魔女":
            screen.blit(self.witch, [660, 170]) # 魔女
        else:
            screen.blit(self.steve, [690, 250])  # スティーブ

        # タイトル文字
        title_text = self.font2.render("MineCraft", True, BLACK)
        title_text2 = self.font2.render("? 人狼 ?", True, BLACK)
        screen.blit(title_text, (WIDTH // 2 - title_text.get_width() // 2, 100))
        screen.blit(title_text2, (WIDTH // 2 - title_text2.get_width() // 2, 200))

        # メニュー選択
        menu_select(screen, self.font, self.title_select, self.select)


#導入画面      
class Introduction(pg.sprite.Sprite):
    """
    導入画面画面を管理するクラス
    """
    def __init__(self, music_manager):
        self.font = pg.font.Font(FONT, 30)  # メニューのフォント
        self.music_manager = music_manager
        self.bg_img = pg.image.load("images/night.png")
        self.story = [
            "とある村で、村人が行方不明になる事件が起きていた。",
            "その噂を聞きつけ、真実を解き明かす旅人である、”あなた”が村を訪れた。",
            "調べによると、この村に'魔女'が潜んでいるという。",
            "魔女は動物に化ける不思議な力を持ち、夜になると村人を襲うらしい。",
            "村人たちはあなたの助けを借り、魔女を追い出すために立ち上がることにした。",
            "しかし、誰が本当に味方なのかは誰にも分からない……。"
        ]

        self.story_index = 0
        self.flag = 0

    def key_event(self, event):
        if event.type == KEYDOWN:
            if event.key == K_RETURN:
                self.story_index += 2
                if self.story_index > len(self.story) - 2:
                    self.flag = 1
        

    def update(self, screen):
        """
        描画処理
        """
        if self.flag == 0:
            # 背景画像を描画
            screen.blit(self.bg_img, [0, 0])

            # 背景として、半透明な白い矩形を描画
            bg_surface = pg.Surface((WIDTH, 300), flags=pg.SRCALPHA)
            bg_surface.fill((255, 255, 255, 150)) 
            screen.blit(bg_surface, (0, 200))
            # テキストを描画
            story_text = self.font.render(self.story[self.story_index], True, BLACK)
            screen.blit(story_text, (20, 250))
            story_text2 = self.font.render(self.story[self.story_index + 1], True, BLACK)
            screen.blit(story_text2, (20, 350))

        pg.display.update()


#モブ(キャラクター)
class Mobs:
    """モブ（プレイヤー・NPC）に関するクラス"""
    def __init__(self, name):
        self.name = name #名前
        self.role = None #役職
        self.trust = {} #各モブに対する信用度
        self.hate = {} #各モブに対するヘイト度
        self.life = 1 #生存：１、死亡：０
        self.target = None #投票先（最もヘイトが高いキャラの名前）
        self.vote_message = f"{self.name}：未投票" #表示メッセージ
        self.my_targets = []

    def set_role(self, role):
        """役職を設定"""
        self.role = role

    def set_trust(self, target, value):
        """信頼度を設定"""
        self.trust[target.name] = value

    def set_hate(self, target, value):
        """敵対度を設定"""
        self.hate[target.name] = value

    def vote(self):
        """投票に関する処理"""
        if self.hate and self.life == 1:
            # 敵対度が最も高い相手をtargetに入れる
            target = max(self.hate, key=self.hate.get)
            self.target = target
            self.vote_message = f"{self.name}は{target}に投票しました。" 

    def __str__(self):
        return f"{self.name} -> 役職: {self.role}, 信頼: {self.trust}, 敵対: {self.hate}\n"


#プレイヤー
class Player(pg.sprite.Sprite):
    def __init__(self, role):
        self.role = role
        self.method = 0
    
    def update(self):
        if self.method == 1:
            return "あなたは通報されました。"
        elif self.method == 2:
            return "あなたは襲撃されました。"


#エンディングフラグ
class EndFlag:
    def __init__(self):
        self.end = None

    def update(self):
        game_mode = None
        if self.end == "end01":
            game_mode = 10
        elif self.end == "end02":
            game_mode = 11
        elif self.end == "end03":
            game_mode = 12
        elif self.end == "end04":
            game_mode = 13
        if game_mode:
            return game_mode


#議論画面
class Discussion(pg.sprite.Sprite):
    "議論画面に関するクラス"
    def __init__(self, music_manager, mobs:Mobs, end_flag:EndFlag, player:Player):
        """
        初期化関数
        引数 mobs：モブのインスタンス変数のリスト
        引数 end_flag：エンディングフラグ
        引数 player：プレイヤークラスのインスタンス
        """
        self.bg_img = pg.transform.rotozoom(pg.image.load(f"images/discuss.png"), 0, 0.7) # 背景画像
        self.font = pg.font.Font(FONT_B, 30) # 太字フォント１
        self.font2 = pg.font.Font(FONT_B, 20) # 太字フォント２
        self.font3 = pg.font.Font(FONT, 40) # 通常フォント１
        self.flag = 0 # フラグ（ページ数）
        self.mobs = mobs # モブのインスタンス変数のリスト
        self.report = None  # 通報の有無
        self.end_flag = end_flag # エンディング
        self.player = player # プレイヤー
        self.turn = 0 # ターン数（経過日数）

    def key_event(self, event):
        """
        キーボード入力に関する関数
        """
        if event.type == KEYDOWN and event.key == K_RETURN:
            self.flag += 1

    def update(self, screen):
        """
        議論画面の更新に関する関数
        引数 screen：pg.Surface
        """
        screen.blit(self.bg_img, [0, 0]) # 背景表示
        bg_black = pg.Surface((WIDTH, HEIGHT), flags=pg.SRCALPHA) # 黒のフィルター
        bg_black.fill((0, 0, 0, 100)) 
        screen.blit(bg_black, (0, 0))
        turn_text = self.font3.render(f"{self.turn}日目", True, WHITE) # 経過日数表示
        screen.blit(turn_text, (760, 30))


        #　<<<　通報に関する処理　>>>
        if self.flag == 2:
            screen.fill((0, 0, 0))
            if self.report != None:
                if self.report == "旅人":
                    guide_text = self.font3.render("あなたは追放されました。", True, WHITE)
                    if self.player.role == "魔女":
                            self.end_flag.end = "end04"
                    else:
                        self.end_flag.end = "end03"

                else:
                    guide_text = self.font3.render(f"{self.report}が追放されました。", True, WHITE)
                        

            screen.blit(guide_text, (WIDTH // 2 - guide_text.get_width() // 2, 400))
        elif self.flag == 3:
            pass
        else:
            if self.flag == 0: #最初の画面
                guide_text = self.font.render("議論を開始します。", True, WHITE)
                bg_surface = pg.Surface((270, 400), flags=pg.SRCALPHA)
               
            elif self.flag == 1:# 投票結果の表示
                bg_surface = pg.Surface((470, 400), flags=pg.SRCALPHA)
                guide_text = self.font.render("結果を表示します。", True, WHITE)
 
            screen.blit(guide_text, (WIDTH // 2 - guide_text.get_width() // 2, 400))
            
            # 投票状況表示用の背景
            bg_surface.fill((255, 255, 255, 100)) 
            screen.blit(bg_surface, (0, 0))

            for i, mob in enumerate(self.mobs):
                if mob.life == 1:
                    text = self.font2.render(f"{mob.vote_message}", True, (0,0,0))
                else:
                    text = self.font2.render(f"{mob.name}", True, (255,0,0))
                screen.blit(text, (20, 40 + 40 * i))
        pg.display.update()


def you_dide(way,screen,font,flag):
    screen.fill((0, 0, 0))
    if way == "vote":
        test = font.render("あなたは通報されました。", True, WHITE)
    else:
        if flag == 1:
            test = font.render("あなたは襲撃されました。", True, WHITE)
            flag = 0

    screen.blit(test, (WIDTH // 2 - test.get_width() // 2, 500))
    # 各画像を描画しながら更新
   
    pg.display.update()  # 画面を更新
    pg.time.delay(1000)  # 1秒間遅延
    return flag
    

#会話画面
class Talk(pg.sprite.Sprite):
    def __init__(self, mobs, talk_text, img):
        self.bg_img = pg.transform.rotozoom(pg.image.load(f"images/discuss.png"), 0, 0.7)
        self.font = pg.font.Font(FONT, 40)  # メニューのフォント
        self.talk_chara = None
        self.mobs = mobs
        self.talk_text = talk_text
        self.img = img
        self.flag = 0
        self.select = 0
        self.page = 0
        self.select_charas = None

    def key_event(self, event):
        if self.page > 0:
            if event.type == KEYDOWN and event.key == K_RETURN:
                self.page += 1
        else:
            if event.type == KEYDOWN:
                if self.select_charas:
                    if event.key == K_UP:
                        self.select = (self.select - 1) % len(self.select_charas)
                    elif event.key == K_DOWN:
                        self.select = (self.select + 1) % len(self.select_charas)
                    elif event.key == K_RETURN:
                        print("（会話）選択されたキャラ:", self.select_charas[self.select].name)
                        self.page += 1
                        self.talk_chara = self.select_charas[self.select].name

            return None


    def update(self, screen):
        screen.blit(self.bg_img, (0, 0))  # 背景画像を常に描画
        bg_black = pg.Surface((WIDTH, HEIGHT), flags=pg.SRCALPHA)
        bg_black.fill((0, 0, 0, 100)) 
        screen.blit(bg_black, (0, 0))

        if self.page == 0:
            # キャラ選択画面
            self.select_charas = chara_select(screen, self.font, self.mobs, self.select)
        else:
            # トーク画面の処理
            if self.talk_chara:
                for mob in self.mobs:
                    if mob.name == self.select_charas[self.select].name:
                        texts = self.talk_text[mob.name]
                        image = self.img[mob.name][0]
                        position = self.img[mob.name][1]

                        bg_surface = pg.Surface((WIDTH, 300), flags=pg.SRCALPHA)
                        bg_surface.fill((255, 255, 255, 150))
                        screen.blit(bg_surface, (0, 500))

                        # 会話テキストと画像の描画
                        if self.page == 1:
                            talking_text = self.font.render(texts[self.page - 1], True, BLACK)
                        elif self.page == 2:
                            talking_text = self.font.render(f"{texts[self.page - 1]}{mob.target}{texts[self.page]}", True, BLACK)
                        screen.blit(talking_text, (20, 550))
                        screen.blit(image, position)

        pg.display.update()
        

# プレイヤーの選択に関するクラス
class PlayerAction(pg.sprite.Sprite):
    def __init__(self, mobs, action_type):
        self.bg_img = pg.transform.rotozoom(pg.image.load(f"images/discuss.png"), 0, 0.7)
        self.bg_img_night = pg.transform.rotozoom(pg.image.load(f"images/night.png"), 0, 0.7)
        self.font = pg.font.Font(FONT, 40)  # メニューのフォント
        self.mobs = mobs
        self.action_type = action_type  # "vote" または "raid" を指定

        self.flag = 0
        self.select = 0
        self.page = 0
        self.select_charas = None

    def key_event(self, event):
        if self.page == 0:
            if event.type == KEYDOWN and event.key == K_RETURN:
                self.page += 1
        else:
            if event.type == KEYDOWN:
                if self.select_charas:
                    if event.key == K_UP:
                        self.select = (self.select - 1) % len(self.select_charas)
                    elif event.key == K_DOWN:
                        self.select = (self.select + 1) % len(self.select_charas)
                    elif event.key == K_RETURN:
                        self.perform_action()
                        self.page += 1

    def perform_action(self):
        if self.action_type == "vote":
            for mob in self.mobs:
                if mob.name == "旅人":
                    try:
                        mob.target = self.select_charas[self.select].name
                        mob.vote_message = f"{mob.name}は{mob.target}に投票しました。"
                    except IndexError:
                        mob.target = self.select_charas[0].name
                        mob.vote_message = f"{mob.name}は{mob.target}に投票しました。"

        elif self.action_type == "raid":
            for mob in self.mobs:
                if mob.name == "旅人":
                    print(f"あなたは{self.select_charas[self.select].name}を襲撃しました")
        
        elif self.action_type == "fortunes":
            for mob in self.mobs:
                if mob.name == "旅人":
                    print(f"あなたは{self.select_charas[self.select].name}を占いました。")
        
        elif self.action_type == "medium":
            for mob in self.mobs:
                if mob.name == "旅人":
                    print(f"あなたは{self.select_charas[self.select].name}の声を聞きました。")

    def update(self, screen):
        if self.action_type == "vote":
            screen.blit(self.bg_img, (0, 0))  # 背景画像を常に描画
            color = WHITE
        else:
            screen.blit(self.bg_img_night, (0, 0)) 
            color = WHITE

        if self.page == 0:
            if self.action_type == "vote":
                message = "投票先を選んで下さい"
            elif self.action_type == "raid":
                message = "襲撃先を選んで下さい"
            elif self.action_type == "fortunes":
                message = "占い先を選んで下さい"
            elif self.action_type == "medium":
                message = "誰の声を聴きますか？"
            text = self.font.render(message, True, color)
            screen.blit(text, (WIDTH // 2 - text.get_width() // 2, 400))

        elif self.page == 1:
            # キャラ選択画面
            if self.action_type == "medium":
                self.select_charas = chara_select(screen, self.font, self.mobs, self.select, mode="medium")
            else:
                self.select_charas = chara_select(screen, self.font, self.mobs, self.select)

        elif self.page == 2:
            if self.action_type == "raid":
                message = f"あなたは{self.select_charas[self.select].name}を襲撃しました。"
            elif self.action_type == "fortunes":
                message = f"{self.select_charas[self.select].name}は{self.select_charas[self.select].role}でした。"
            elif self.action_type == "medium":
                message = f"{self.select_charas[self.select].name}は{self.select_charas[self.select].role}でした。"
            text = self.font.render(message, True, color)
            screen.blit(text, (WIDTH // 2 - text.get_width() // 2, 400))
            

        pg.display.update()


# プレイヤーの投票先選択
class PlayerVote(PlayerAction):
    def __init__(self, mobs):
        super().__init__(mobs, "vote")


# プレイヤーの襲撃先（魔女の時）
class PlayerRaid(PlayerAction):
    def __init__(self, mobs):
        super().__init__(mobs, "raid")


# プレイヤーの占い先
class PlayerFortunes(PlayerAction):
    def __init__(self, mobs):
        super().__init__(mobs, "fortunes")


# プレイヤーの霊媒先？
class PlayerMedium(PlayerAction):
    def __init__(self, mobs):
        super().__init__(mobs, "medium")

#夜
class Night(pg.sprite.Sprite):
    def __init__(self, music_manager, mobs: list, end_flag:EndFlag, player_role):
        self.font = pg.font.Font(FONT, 40)  # メニューのフォント
        self.music_manager = music_manager
        self.bg_img = pg.image.load("images/night2.png")
        self.flag = 0
        self.mobs = mobs 
        self.text = None
        self.ending = end_flag
        self.player_role = player_role
        self.live_num = 0
        self.action_flag = 0

    def key_event(self, event):
        if event.type == KEYDOWN and event.key == K_RETURN:
            self.flag += 1

    def banish(self,screen,font):
        """追放に関する関数"""
        attacked = False  # 襲撃が発生したか？
        witch_alive = any(mob.role == "魔女" and mob.life == 1 for mob in self.mobs)  # 魔女が生存しているか

        #　<<<　襲撃に関する処理　>>>>
        self.live_num = 0
        if witch_alive:
            for mob in self.mobs:
                if mob.life == 1:
                    self.live_num += 1
                if mob.role == "魔女" and mob.life == 1:
                    if mob.name == "旅人":
                        pass
                    else:
                        target_name = max(mob.hate, key=mob.hate.get)
                        target = next((m for m in self.mobs if m.name == target_name and m.life == 1), None)
                        
                        if target:
                            if target.name == "旅人":
                                print("あなたは襲撃されました")
                                self.text = self.font.render("あなたは襲撃されました。", True, WHITE)
                                self.ending.end = "end03"
                                break
                            self.text = self.font.render("村の人数が減った気がする……", True, WHITE)
                            print(f"(襲撃){mob.name}は{target.name}を襲いました！")
                            target.life = 0
                            

                            attacked = True

                            # 追放者が「旅人」の場合エンディングフラグを設定
                            if target.role != "魔女" and target.name == "旅人":
                                flag = 1
                                flag = you_dide("vote",screen,font,flag)

                                if self.player_role == "魔女":  # 魔女の勝利
                                    self.ending.end = "end02"
                                else:
                                    self.ending.end = "end03"

            # 残り人数を確認
            if self.live_num <= 3:
                if not self.ending.end:  # エンディングフラグが設定されていない場合
                    if self.player_role == "魔女":  # 魔女の勝利
                        self.ending.end = "end02"
                    elif self.player_role == "旅人":  # 村人の敗北
                        self.ending.end = "end03"
            
        # 魔女がいない場合、村人勝利
        if not attacked and not witch_alive:
            self.text = self.font.render("誰も襲われませんでした。", True, WHITE)
            self.ending.end = "end01"  # 村人として勝利


    def update(self, screen):
        """
        描画処理
        """
        screen.blit(self.bg_img, [0, 0])  # 背景画像を描画

        if self.flag == 0:
            # 夜の導入メッセージを表示
            self.text = self.font.render("平和な夜であることを願おう...", True, WHITE)
        if self.flag == 2:
            self.banish(screen, self.font)

        # 共通のテキスト描画
        screen.blit(self.text, (WIDTH // 2 - self.text.get_width() // 2, 350))  # 中央揃えで描画
        pg.display.update()


class Ending(pg.sprite.Sprite):
        """
        エンディング画面を管理するクラス
        """
        def __init__(self, music_manager, kind):
            self.font = pg.font.Font(FONT, 30)  # メニューのフォント
            self.music_manager = music_manager
            
            self.kind = kind
            self.story_index = 0
            self.flag = 0

        def key_event(self, event):
            if event.type == KEYDOWN:
                if event.key == K_RETURN:
                    pg.quit()
                    sys.exit()            

        def update(self, screen):
            """
            描画処理
            """
            if self.flag == 0:
                if self.kind == "win_as_village":
                    self.bg_img = pg.image.load("images/clear.png")
                    self.story = [
                        "あなたは魔女を暴き出し、村を守ることが出来た。",
                        "あなたは、この村の英雄として語り継がれるだろう。",
                    ]
                elif self.kind == "win_as_witch":
                    self.bg_img = pg.image.load("images/witch_end.png")
                    self.story = [
                        "村の制圧に成功",
                        "良い実験場所を手に入れることが出来た....",
                    ]
                    print("魔女")
                elif self.kind == "lose_as_village":
                    self.bg_img = pg.image.load("images/witch_end.png")
                    self.story = [
                        "魔女の策略により村は壊滅した。",
                        "果たして、どこで間違えてしまったのだろう...",
                    ]
                elif self.kind == "lose_as_witch":
                    self.bg_img = pg.image.load("images/clear.png")
                    self.story = [
                        "あなたの正体は暴かれ、村人たちの団結によって滅ぼされた。",
                        "しかし、きっと次なる魔女が村を襲うだろう。",
                    ]
                    print("村負け")
                elif self.kind == "creeper_exp":
                    self.bg_img = pg.image.load("images/clear.png")
                    self.story = [
                        "クリーパーにより、勝者なき終焉を迎えた……",
                        "誰が魔女だったのか…真相は闇に消えた",
                    ]

                # 背景画像を描画
                screen.blit(self.bg_img, [0, 0])

                # 半透明な白い矩形を描画
                bg_surface = pg.Surface((WIDTH, 300), flags=pg.SRCALPHA)
                bg_surface.fill((255, 255, 255, 150)) 
                screen.blit(bg_surface, (0, 200))
                # テキストを描画
                story_text = self.font.render(self.story[self.story_index], True, BLACK)
                screen.blit(story_text, (20, 250))  # 中央揃えで描画
                story_text2 = self.font.render(self.story[self.story_index + 1], True, BLACK)
                screen.blit(story_text2, (20, 350))  # 中央揃えで描画

            pg.display.update()  # 画面を更新


class TalkingMobs(pg.sprite.Sprite):
    def __init__(self, mobs):
        self.logs = []
        self.mobs = mobs


    
    def update(self):
        for mob in self.mobs:
            most_trust = max(mob.trust, key = mob.trust.get)
            print(f"{mob.name}:{most_trust}")
        pass


class SpecialRole(pg.sprite.Sprite):
    def __init__(self, mob_instance:str, mobs:Mobs, role:str, co:str):
        self.mob = mob_instance
        self.mobs = mobs
        self.role = role
        self.co = co
        self.talking_logs = []
    
    def role_actions(self):
        if self.role == "占い師" and self.mob.life == 1:
            fortune = self.mobs[self.mob.name == self.mob.target]
            if fortune.life == 1 and (fortune.target not in self.mob.my_targets):
                self.mob.my_targets.append(fortune)
            else:
                target_num = random.randint(0, live_num-1)
                m.my_targets.append(mobs[target_num])

            if m.target == "魔女":
                m.hate[fortune.name] = 100
            else:
                m.trust[fortune.name] = 100
            print(f"(占い){m.name}は{fortune.name}を占いました。")
        
        if m.role == "霊媒師" and m.life == 1:
            print(died_chara)
            medium = next((mob for mob in mobs if mob.name == died_chara), None)
            m.my_targets.append(medium)
            print(f"died_chara:{medium.name}")
            if medium.role == "魔女":
                m.hate[medium] = 100
            else:
                m.trust[medium] = 100
            print(f"(霊媒){m.name}は{medium.name}の声を聴きました")



#結果画面の処理
def result(screen,font):
    screen.fill((0, 0, 0))
    test = font.render("結果を表示します。", True, WHITE)
    screen.blit(test, (WIDTH // 2 - test.get_width() // 2, 500))
    
    #
    pg.display.update()  # 画面を更新


#効果音
def load_sound(file):
    """
    音源を読み込む関数
    引数1 file：音源ファイル
    """
    if not pg.mixer:
        return None
    try:
        sound = pg.mixer.Sound(file) #Soundオブジェクト作成
        return sound
    except pg.error:
        print(f"Warning, unable to load,{file}")
    return None


#メニュー選択
def menu_select(screen, font, selects_item, select):
    """
    メニュー項目を描画する関数
    引数
    screen: 描画対象のSurface
    font: 使用するフォント
    selects_item: メニュー項目のリスト
    select: 現在選択中のインデックス
    """
    arrow = ">"
    for i, item in enumerate(selects_item):
        if i == select:
            font_color = GREEN  # 選択中の項目は緑色
            text = font.render(f"{arrow} {item}", True, font_color)  # 矢印付き
        else:
            font_color = BLACK
            text = font.render(f" {item}", True, font_color)
        
        
        screen.blit(text, (WIDTH // 2 - text.get_width() // 2, 400 + i * 100))


#キャラ選択
def chara_select(screen, font, mobs, select, mode="alive"):
    """
    メニュー項目を描画する関数
    引数
    screen: 描画対象のSurface
    font: 使用するフォント
    mobs: キャラクターオブジェクトのリスト
    select: 現在選択中のインデックス
    mode: 表示モード ("alive" で生存者を表示, "medium" で死者を表示)
    """
    selects_chara = []
    for mob in mobs:
        if mob.name == "旅人":
            continue
        if mode == "medium" and mob.life == 0:  # 死者を選択するモード
            selects_chara.append(mob)
        elif mode != "medium" and mob.life == 1:  # 生存者を選択するモード
            selects_chara.append(mob)

    arrow = ">"
    line_height = 60  # 各行の高さ
    num_chars = len(selects_chara)  # 表示対象のキャラクター数
    total_height = num_chars * line_height  # テキスト全体の高さ
    start_y = (HEIGHT - total_height) // 2  # 中央揃えのための開始Y座標

    for i, chara in enumerate(selects_chara):
        if i == select:
            font_color = GREEN  # 選択中の項目は緑色
            text = font.render(f"{arrow} {chara.name}", True, font_color)  # 矢印付き
        else:
            font_color = WHITE
            text = font.render(f" {chara.name}", True, font_color)
        
        # 各項目の描画位置を調整
        text_x = WIDTH // 2 - text.get_width() // 2
        text_y = start_y + i * line_height
        screen.blit(text, (text_x, text_y))
    
    return selects_chara


#loading画面の処理
def loading(screen,font):
    screen.fill((0, 0, 0))
    chest = pg.image.load(f"images/chest.png") #チェスト

    images = [chest, chest, chest]
    test = font.render("Now Loading...", True, WHITE)
    screen.blit(test, (WIDTH // 2 - test.get_width() // 2, 500))
    # 各画像を描画しながら更新
    for i, img in enumerate(images):
        screen.blit(img, (170 + 260 * i, 300))  # 画像の位置を調整
        pg.display.update()  # 画面を更新
        pg.time.delay(1000)  # 1秒間遅延
    screen.fill((0, 0, 0))  # 再度画面を黒で塗りつぶす
    pg.display.update()  # 画面を更新


#タスク振り分け
def assignment_role(discuss = None):
    # キャラクターのリストを作成
    mobs = [
        Mobs("旅人"),
        Mobs("鶏"),
        Mobs("製図家"),
        Mobs("石工"),
        Mobs("羊飼い"),
        Mobs("商人"),
        Mobs("豚"),
        Mobs("アイアンゴーレム"),
        Mobs("クリーパー"),
    ]

    # 役職を定義
    roles = [
        "魔女",      # 人狼的な役職
        "占い師",    # 特殊能力持ち
        "霊媒師",    # 特殊能力持ち
        "狂人"
    ] + ["村人"] * (len(mobs) - 4)  # 残りはすべて村人

    # 役職をシャッフルして割り振り
    random.shuffle(roles)
    for i, mob in enumerate(mobs):
        mob.set_role(roles[i])
    
    # 信頼度と敵対度をランダムに設定
    for mob in mobs:
        for target in mobs:
            if mob.name != target.name:
                num = random.randint(0, 100)
                mob.set_trust(target, num)
                mob.set_hate(target, 100 - num)

    print("===ロールを表示します===")
    # 割り振り結果を表示
    for mob in mobs:
        print(mob)
    print("=============")
    return mobs


#信用度
def trust_status(mobs, me, target, trust_value = 0):
    for mob in mobs:
        if mob["name"] == me:
            mob["trust"][target] = trust_value


#憎み
def hate_status(mobs, me, target, hate_value = 0):
    for mob in mobs:
        if mob["name"] == me:
            mob["hate"][target] = hate_value


def result_voting(mobs):
    votes = {}
    for mob in mobs:
        if mob.name not in votes:
            votes[mob.name] = 0
        if mob.target not in votes:
            votes[mob.target] = 1
            continue
        
        votes[mob.target] += 1
    if votes:

        most_voted = max(votes, key=votes.get)
        return most_voted
    return None


def reset_status(mobs):
    """
    敵対度を再設定する関数
    """
    for mob in mobs:
        if mob.life == 1:  # 生存している場合のみ設定
            for target in mobs:
                if mob.name != target.name:  # 自分以外
                    if target.life == 0:  # 生存中の場合
                        mob.set_hate(target, 0)  # 敵対度を0にリセット


def npc_role_action(mobs:Mobs, live_num:int, died_chara):
    
    for m in mobs:
        if m.role == "占い師" and m.life == 1:
            fortune = mobs[m.name == m.target]
            if fortune.life == 1 and (fortune.target not in m.my_targets):
                m.my_targets.append(fortune)
            else:
                target_num = random.randint(0, live_num-1)
                m.my_targets.append(mobs[target_num])

            if m.target == "魔女":
                m.hate[fortune.name] = 100
            else:
                m.trust[fortune.name] = 100
            print(f"(占い){m.name}は{fortune.name}を占いました。")
        
        if m.role == "霊媒師" and m.life == 1:
            print(died_chara)
            medium = next((mob for mob in mobs if mob.name == died_chara), None)
            m.my_targets.append(medium)
            print(f"died_chara:{medium.name}")
            if medium.role == "魔女":
                m.hate[medium] = 100
            else:
                m.trust[medium] = 100
            print(f"(霊媒){m.name}は{medium.name}の声を聴きました")






def main():
    # 初期化・基本設定
    pg.init()
    pg.display.set_caption("タイトル画面")
    pg.mixer.init()
    screen = pg.display.set_mode((WIDTH, HEIGHT))
    font = pg.font.Font(FONT, 40)  # メニューのフォント
    font2 = pg.font.Font(FONT_B, 80)  # タイトル文字のフォント


    # ===クラスインスタンス生成===
    # Music
    music_manager = MusicManager() 
    title_bgm = pg.mixer.Sound("sound/title.mp3")
    title_bgm.set_volume(0.2)
    intro_bgm = pg.mixer.Sound("sound/syp_bgm.mp3")
    intro_bgm.set_volume(0.2)
    select_sound = pg.mixer.Sound("sound/select_sound.mp3")
    select_sound.set_volume(1.0)  # 最大音量
    done = pg.mixer.Sound("sound/done.mp3") # 決定音


    # オブジェクト
    mobs = assignment_role()
    for mob in mobs:
        if mob.name == "旅人":
            #mob.role = "霊媒師"
            role = mob.role

    player = Player(role)
    print(f"あなたの役職は{player.role}です")
    print("=========")



    # シーン
    ending_flag = EndFlag()
    title_screen = Title(font, font2, music_manager, select_sound, done, player.role)
    introduction_story = Introduction(music_manager)
    discuss = Discussion(music_manager,mobs, ending_flag,player)
    night = Night(music_manager, mobs,ending_flag, player.role)
    player_vote = PlayerVote(mobs)
    player_raid = None
    player_medium = None
    player_fortune = None
    talking_mob = TalkingMobs(mobs)


    if player.role == "魔女":
        player_raid = PlayerRaid(mobs)
    elif player.role == "霊媒師":
        player_medium = PlayerMedium(mobs)
    elif player.role == "占い師":
        player_fortune = PlayerFortunes(mobs)



    # 初期化
    game_mode = "title"
    key_enter = 0
    turn_count_flag = 0
    action_flag = 0
    live_num = len(mobs)
    died_chara = None

    talk_text = {
        "鶏":["コケッ！","コケコッココケ！（犯人は","）"],
        "製図家":["全く。なんでこんなことになったんだ。","俺の中では犯人は","だな。"],
        "石工":["こんにちは。","私は、","が怪しいと思ってるよ。"],
        "羊飼い":["こんにちは。","私は、","が怪しいと思ってるよ。"],
        "商人":["こんにちは。","私は、","が怪しいと思ってるよ。"],
        "豚":["こんにちは。","私は、","が怪しいと思ってるよ。"],
        "アイアンゴーレム":["……","……(","…不審)"],
        "クリーパー":["今日も良い爆発日和だね","僕は、","が怪しいと思ってるよ。"]
        }
    imgs = {
            "鶏": [pg.transform.rotozoom(pg.image.load(f"images/bird.png"), 0, 1.15),(600,250)],
            "製図家":[pg.transform.rotozoom(pg.image.load(f"images/v2.png"), 0, 1.15),(500,50)],
            "石工":[pg.transform.rotozoom(pg.image.load(f"images/v3.png"), 0, 0.8),(600,150)],
            "羊飼い":[pg.transform.rotozoom(pg.image.load(f"images/v1.png"), 0, 1.15),(500,50)],
            "商人":[pg.transform.rotozoom(pg.image.load(f"images/shopper.png"), 0, 1.15),(500,50)],
            "豚":[pg.transform.rotozoom(pg.image.load(f"images/pig.png"), 0, 1.15),(500,50)],
            "アイアンゴーレム":[pg.transform.rotozoom(pg.image.load(f"images/iron.png"), 0, 1.15),(500,50)],
            "クリーパー":[pg.transform.rotozoom(pg.image.load(f"images/cl.png"), 0, 1.4),(600,250)]
        }

    talking = Talk(mobs, talk_text, imgs)
    
    
    while True:
        # イベント処理
        for event in pg.event.get():
            if event.type == QUIT:
                pg.quit()
                sys.exit()

            # ====タイトル画面====
            if game_mode == "title":  
                selected = title_screen.event(event) # 選択肢

                if selected is not None:
                    if selected == 0:  # はじめる
                        game_mode = "intro"
                        loading(screen, font2) # ローディング画面の表示

                    elif selected == 1:  # そうさせつめい
                        game_mode = "discuss"

                    elif selected == 2:  # せってい
                        game_mode = "talk"


            #====導入画面=====
            elif game_mode == "intro": 
                introduction_story.key_event(event)
                if introduction_story.flag == 1: #導入文が全て表示されたら
                    game_mode = "discuss" #議論画面（ゲーム画面に移行）
                
            #====議論モード====
            elif game_mode == "discuss":
                discuss.key_event(event)
                if discuss.flag == 1:
                    #トークモードに遷移
                    if talking.flag == 0:
                        game_mode = "talk"
                    for mob in mobs:
                        if mob.name == "旅人":
                            continue
                        mob.vote()
                        

                elif discuss.flag == 2:
                    most  = result_voting(mobs)
                    if most:
                        # 名前から該当するインスタンスを検索
                        most = next((mob for mob in mobs if mob.name == most), None)
                        if most and most.life == 1:
                            died_chara = most.name
                            most.life = 0
                            discuss.report = most.name
                            print(f"(追放){most.name} が追放されました！")
                            reset_status(mobs)
                            
                            
                #夜画面に遷移
                elif discuss.flag == 3:
                    night.flag = 0
                    if not ending_flag.end:
                        game_mode = "night"
                    else:
                        game_mode = "result"
                reset_status(mobs)

            #====会話画面====
            elif game_mode == "talk":
                talking.key_event(event)
                if talking.page == 3:
                    talking_mob.update()
                    talking.flag = 1
                    talking.page = 0

                    game_mode = "vote"
            
            # ==プレイヤー投票==
            elif game_mode == "vote":
                player_vote.key_event(event)
                if player_vote.page == 2:
                    player_vote.flag = 1
                    player_vote.page = 0

                    game_mode = "discuss"

            # ===プレイヤー襲撃====
            elif game_mode == "player_raid":
                player_raid.key_event(event)
                if player_raid.page == 3:
                    player_raid.flag = 1
                    player_raid.page = 0

                    game_mode = "night"

            # ===プレイヤー　占い====
            elif game_mode == "player_fortune":
                player_fortune.key_event(event)
                if player_fortune.page == 3:
                    player_fortune.flag = 1
                    player_fortune.page = 0

                    game_mode = "night"


            #　===プレイヤー　霊媒====
            elif game_mode == "player_medium":
                player_medium.key_event(event)
                if player_medium.page == 3:
                    player_medium.flag = 1
                    player_medium.page = 0
                    game_mode = "night"


            # ===夜===
            elif game_mode == "night":
                if action_flag == 0 and night.flag == 1:
                    if player.role == "魔女":
                        game_mode = "player_raid"
                        night.flag = 2
                        night.action_flag = 1

                    elif player.role == "占い師":
                        game_mode = "player_fortune"
                        night.flag = 2
                        night.action_flag = 1

                    elif player.role == "霊媒師":
                        game_mode = "player_medium"
                        night.flag = 2
                        night.action_flag = 1
                    else:
                        night.flag = 2
                        night.action_flag = 1


                turn_count_flag = 0
                if night.flag == 0: #平和な夜を、、
                    night.key_event(event)
                    if turn_count_flag == 0:
                        discuss.turn += 1
                        turn_count_flag = 1
                elif night.flag == 2:  # 数減った？
                    night.key_event(event)
                    
                elif night.flag == 3:  # 結果・議論画面どちらか表示
                    npc_role_action(mobs, live_num, died_chara)
                    reset_status(mobs)  # 状態リセット
                    discuss.flag = 0  # 議論フェーズをリセット
                    if not ending_flag.end:  # エンディングフラグが未設定の場合
                        for mob in mobs:
                            mob.vote_message = f"{mob.name}：未投票"
                            
                        game_mode = "discuss"  # 次の議論フェーズに移行
                        talking.flag = 0
                        night.action_flag = 0
                    else:
                        game_mode = "result"  # 結果表示モード


            # ====襲撃があれば表示===
            elif game_mode == "raid":
                if not ending_flag.end:
                    discuss.flag = 0
                    game_mode = "talk"


            elif game_mode == "result":
                if event.type == KEYDOWN and event.key == K_RETURN:
                    key_enter = 1




        # ====画面描画=====
        if game_mode == "title":
            title_screen.update(screen)
        
        elif game_mode == "intro":
            if introduction_story:
                introduction_story.update(screen)


        elif game_mode == "discuss":
            discuss.update(screen)
    
        elif game_mode == "talk":
            talking.update(screen)
        
        elif game_mode == "player_raid":
            player_raid.update(screen)

        elif game_mode == "player_fortune":
            player_fortune.update(screen)
            
        elif game_mode == "player_medium":
            player_medium.update(screen)

        elif game_mode == "vote":
            player_vote.update(screen)

        elif game_mode == "night":
            night.update(screen)
        
    
        #エンディング処理
        elif game_mode == "result":
            pg.display.update()
            mode = ending_flag.update()
            result(screen, font)

            if key_enter == 1:
                if mode:
                    game_mode = mode
                if game_mode == 10: #村人として勝利
                    ending = Ending(music_manager, "win_as_village")

                elif game_mode == 11: #魔女として勝利
                    ending = Ending(music_manager, "win_as_witch")
                    
                elif game_mode == 12: #村人として敗北
                    ending = Ending(music_manager, "lose_as_village")
    
                elif game_mode == 13: #魔女として敗北
                    ending = Ending(music_manager, "lose_as_witch")
                
                ending.update(screen)

        live_num = 0    

        for mob in mobs:
            if mob.life == 1:
                live_num += 1

        pg.display.update()

if __name__ == "__main__":
    main()