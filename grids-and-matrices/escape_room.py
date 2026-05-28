# validation helper function
def is_valid(room, r, c):
  return 0 <= r < len(room) and 0 <= c < len(room[0]) and room[r][c] != 1

# grid traversal function with directions array included
def valid_moves(room, r, c):
  moves = []
  directions = [[-1,0],[0,1],[1,0],[0,-1]] # DIRECTIONS ARRAY
  for dir_r, dir_c in directions: # for each row and column in the matrix...
    new_r = r + dir_r
    new_c = c + dir_c
    if is_valid(room, new_r, new_c):
      moves.append([new_r, new_c])
  return moves

def main():
  print("Escape Room")
  room = [[0,1,0,0,0], 
        [1,0,1,0,0], 
        [0,1,0,0,0], 
        [0,0,0,0,0]]
  moves = valid_moves(room, 2,3)
  print("Cells neighboring [2,3]")
  for move in moves:
    print(move)

main()  