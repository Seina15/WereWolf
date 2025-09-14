from system import BaseSystem
import player

b = BaseSystem()
b.start_game()
print("===============")
print("セッションを開始します。")
print(f"あなたの役職は{b.you}です。")


print("＜ 参加者 ＞")
charas = ""
for i in range(b.player_num):
    charas +=b.role_names[i] + ", "

print("COがあればCOをしてください。")
print(b.coming_out())



print(f"会話するキャラを選択してください{charas}")
select = input("選択するキャラ：")

