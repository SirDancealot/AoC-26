grids = 0
rotation_grids = 0
with open("./03/input.txt") as file:
    trees = [['#' == char for char in line.strip()] for line in file.readlines() if line != ""]
    for x in range(len(trees[0])-1):
        for y in range(len(trees)-1):
            for grid_size in range(1, min(len(trees)-x, len(trees[1])-y)):
                if trees[x][y] and trees[x+grid_size][y] and trees[x][y+grid_size] and trees[x+grid_size][y+grid_size]:
                    grids += 1
    for x in range(len(trees[0])-1):
        for y in range(len(trees)-1):
            for grid_size in range(1, min(len(trees)-x, len(trees[1])-y)):
                for rotation in range(grid_size):
                    if trees[x+rotation][y] and trees[x+grid_size][y+rotation] and trees[x][y+grid_size-rotation] and trees[x+grid_size-rotation][y+grid_size]:
                        rotation_grids += 1
print(grids)
print(rotation_grids)