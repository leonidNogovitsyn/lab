heights = [165, 172, 180, 185, 182, 175, 168, 185]

max_height = max(heights)

count = heights.count(max_height)

print("самый высокий рост:", max_height)
print("количество учеников с этим ростом:", count)

C = [
    [1,  2,  3,  4,  5],
    [6,  7,  8,  9, 10],
    [11, 12, 13, 14, 15],
    [16, 17, 18, 19, 20]
]

for i in range(len(C)):
    row_sum = sum(C[i])
    print(f"сумма {i+1}-й строки:", row_sum)