arrayofRows = [
  ["5","3",".",".","7",".",".",".","."],
  ["6",".",".","1","9","5",".",".","."],
  [".","9","8",".",".",".",".","6","."],
  ["8",".",".",".","6",".",".",".","3"],
  ["4",".",".","8",".","3",".",".","1"],
  ["7",".",".",".","2",".",".",".","6"],
  [".","6",".",".",".",".","2","8","."],
  [".",".",".","4","1","9",".","2","5"],
  [".",".",".",".","8",".",".","7","9"]
]

sud = {}
for i in range(3):
    for j in range(3):
        sud[(i,j)] = []
print(sud)
for row, eachrow in enumerate(arrayofRows):
    for col, value in enumerate(eachrow):
        if value == '.':
            continue
        else:
            if value not in sud:
                sud[value] = [(row,col)]
                sud[(row//3, col//3)].append(value)
            else:
                arr = sud[value]
                found = False
                for i in arr:
                    if row == i[0] or col == i[1] or ( value in sud[(row//3, col//3)]):
                        print(f"{row}, {col}")
                        found = True
                        break
                if not found:
                    sud[value].append((row,col))
                    sud[(row//3, col//3)].append(value)
if found:
    print("Invalid Sudoku")
else:
    print("Sudoku is valid")