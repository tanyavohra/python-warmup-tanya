lottery_numbers = {13,12,3,2,1,9}

# Here are your players; find out who has the most numbers matching lottery_numbers!
players = [
    {"name": "Rolf", "numbers": {1, 3, 5, 7, 9, 11}},
    {"name": "Charlie", "numbers": {2, 7, 9, 21, 10, 5}},
    {"name": "Anna", "numbers": {13,12,3,2,1,9}},
    {"name": "Jen", "numbers": {19, 20, 12, 7, 3, 5}},
]

max_match=0
winner=players[0]['name']

for player in players:
    matching=player['numbers'].intersection(lottery_numbers)
    if len(matching)>max_match:
        max_match=len(matching)
        winner=player['name']
print(f"{winner} won {100**len(matching)}")
# Then, print out a line such as "Jen won 1000.".
# The winnings are calculated with the formula:
# 100 ** len(numbers_matched)
