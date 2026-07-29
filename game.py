import random

cards = ["A", 2, 3, 4, 5, 6, 7, 8, 9, 10, "J", "Q", "K"]

your_card = []

total = 0
Ace_in_total = 0
Ace_count = 0

for i in range(2):
   choice_card = random.choice(cards)
   your_card.append(choice_card)
   if choice_card == "A":
      total += 1
      Ace_count += 1
   elif choice_card == "J" or choice_card == "Q" or choice_card == "K":
      total += 10
   else:
      total += choice_card

for i in range(Ace_count):
   Ace_in_total = total + 10
   
print(your_card)

if Ace_in_total > 21 or Ace_in_total == 0:
   print(total)
else:
   print(total,"または",Ace_in_total)