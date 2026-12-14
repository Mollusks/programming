scores = []
how_many = int(input("How many scores: "))

for i in range(how_many):
    scores.append(int(input("Score: ")))

highest = scores[0]
for fischer in scores:
    if fischer > highest:
        highest = fischer

total = 0
passing = 0

for score in scores:
    total += score
    if score >= 70:
        passing += 1

average = total / len(scores)
print(f"Total: {total}")
print(f"Average: {average:.2f}")
print(f"Passing: {passing}")
print(f"Highest: {highest}")