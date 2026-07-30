import random

cards = ["A", 2, 3, 4, 5, 6, 7, 8, 9, 10, "J", "Q", "K"]

your_card = []

total = 0
ace_in_total = 0
ace_count = 0

def result():
   if total < 21:
      print("最終結果は",max(total,ace_in_total),"です。")
   else:
      print("最終結果は",total,"です。")

for i in range(2):
   choice_card = random.choice(cards)
   your_card.append(choice_card)
   if choice_card == "A":
      total += 1
      ace_count += 1
   elif choice_card == "J" or choice_card == "Q" or choice_card == "K":
      total += 10
   else:
      total += choice_card

if ace_count > 0:
   ace_in_total = total + 10

print(your_card)

if ace_in_total > 21 or ace_in_total == 0:
   print(total)
else:
   print(total,"または",ace_in_total)

if total == 21 or ace_in_total == 21:
   print("ブラックジャック達成")
   print("おめでとうございます！")

while total < 21:
   if total == 21 or ace_in_total == 21:
      break
   print("カードを追加で引きますか？　1：引く 2：引かない")
   taking = int(input())
   if taking == 2:
      break
   elif taking == 1:
         choice_card = random.choice(cards)
   your_card.append(choice_card)
   if choice_card == "A":
      total += 1
      ace_count += 1
   elif choice_card == "J" or choice_card == "Q" or choice_card == "K":
      total += 10
   else:
      total += choice_card

   if ace_count > 0:
      ace_in_total = total + 10

   print(your_card)

   if ace_in_total > 21 or ace_in_total == 0:
      print(total)
   else:
      print(total,"または",ace_in_total) 

   if total == 21 or ace_in_total == 21:
      print("ブラックジャック達成")
      print("おめでとうございます！")
      break

if total > 21:
   print("残念","ゲームオーバー")

if total != 21 and ace_in_total != 21:
   result()