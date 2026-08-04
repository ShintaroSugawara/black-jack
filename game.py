import random

cards = ["A", 2, 3, 4, 5, 6, 7, 8, 9, 10, "J", "Q", "K"]

your_card = []
total = 0
ace_count = 0

def draw_card():
    global total, ace_count

    choice_card = random.choice(cards)
    your_card.append(choice_card)

    if choice_card == "A":
        total += 1
        ace_count += 1
    elif choice_card in ["J", "Q", "K"]:
        total += 10
    else:
        total += choice_card

def get_score():
    if ace_count > 0 and total + 10 <= 21:
        return total + 10
    else:
        return total

def show_cards():
    print("あなたのカード：", your_card)

    score = get_score()
    
    if score != total:
        print("合計：", total, "または", score)
    else:
        print("合計：", total)


for i in range(2):
    draw_card()

show_cards()

while get_score() < 21:
    print("カードを追加で引きますか？ 1：引く 2：引かない")

    taking = input()

    if taking == "1":
        draw_card()
        show_cards()

    elif taking == "2":
        break

    else:
        print("1か2を入力してください。")


score = get_score()

if score == 21:
    print("ブラックジャック達成")
    print("おめでとうございます！")

elif total > 21:
    print("21を超えました。")
    print("残念、ゲームオーバー")

else:
    print("最終結果は", score, "です。")