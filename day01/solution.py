with open ("day01/input.txt") as f:
    lines = f.read().strip().splitlines()
    

amount = {}

for i in lines:
    if i in amount:
        amount[i] += 1
    else:
        amount[i] = 1
        
        
biggest_first = sorted(amount.items(), key=lambda apperence: apperence[1], reverse=True)
smallest_first = sorted(amount.items(), key=lambda apperence: apperence[1])

result_big = 1
result_small = 1

for i in biggest_first[:3]:
    result_big *= int(i[0])

for i in smallest_first[:3]:
    result_small *= int(i[0])

print(result_big)
print(result_small)