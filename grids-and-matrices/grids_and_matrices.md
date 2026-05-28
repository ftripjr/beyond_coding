# Grids and Matrices

What is a matrix?

Matrix - a 2-dimensional array with nested arrays of equal length.

Problems based on board games often use grids: chess or tic-tac-toe.

Grid problems often require some moving between cells, usually as a building block in larger algorithms. 

Example - Escape Room

The following grid represents an escape room. Each cell is either walkable or an obstacle, denoted as 1 or 0, respectively. A player can only move one space at a time - up, down, left, or right. Given the room, and the players starting position, (r,c), return are the IMMEDIATELY available cells they can move to.

```python
# Escape Room

[0, 1, 0, 0, 0]
[1, 0, 1, 0, 0]
[0, 1, 0, 0, 0]
[0, 0, 0, 0, 0]
```
A newbie's approach to this may use 4 conditional statements to traverse up, down, left and right in the grid. This is elementary and opens up the way for bad array index math. Instead use a directions array to generate the neighbor cells in all four directions and a helper function to determine if a given cell is a valid cell.

Python Solution
```python
def is_valid(room, r,c):
    #  validity checks:
    #  0 <= r < len(room)       <----- valid row
    #  0 <= c < len(room[0])    <----- valid col
    #  room[r][c] != 1          <----- open space
    return 0 <= r < len(room) and 0 <= c < len(room[0]) and room[r][c] != 1

def valid_moves(room, r, c):
    moves = []
    directions = [[-1, 0],[1,0],[0,-1],[0,1]]
    for dir_r, dir_c in directions:
        new_r = r + new_r
        new_c = c + new_c
        if is_valid(room, r, c):
            moves.append([new_r, new_c])
    return moves
```

C++ Solution - 
```cpp
#include <cstdlib>
#include <iostream>
#include <string>
#include <vector>
#include <algorithm>
#include <cstdlib>
// validation helper function
bool isValid(const std::vector<std::vector<int>>& room, int r, int c)
{
    return (0 <= r < room.size()) && (0 <= c < room[0].size()) && (room[r][c] != 1);
}
// grid traversal function with directions array included
std::vector<std::vector<int>> validMoves(const std::vector<std::vector<int>> &room, int r, int c)
{
    std::vector<std::vector<int>> moves; // our list of valid cells
    
    const std::vector<std::vector<int>>& directions = {{-1,0},{0,1},{1,0},{0,-1}}; // DIRECTIONS ARRAY
    
    for (std::vector<int> dir : directions) // for each direction in the directions array...
    {
        int newR = r + dir[0];  // new row position
        int newC = c + dir[1];  // new col position
        if(isValid(room, newR, newC))    // check for valid cell
        {      
            moves.push_back({newR, newC});  // add valid cell to list
        }
    } 
    
    return moves;
}

int main()
{    
    std::vector<std::vector<int>> room =   {{0,1,0,0,0}, 
                                            {1,0,1,0,0}, 
                                            {0,1,0,0,0}, 
                                            {0,0,0,0,0}};    
                                            
    std::cout << "escape room:\n";
    std::cout << "Starting at [2][3]\n";
    std::vector<std::vector<int>> moves = validMoves(room, 2, 3);
    for (std::vector<int> move : moves)
    {
        std::cout << "{" << move[0] << "," << move[1] <<  "}" << std::endl;
    }
    return 0;
}
```

REUSABLE IDEA - DIRECTIONS ARRAY

REUSABLE IDEA - VALIDATION WITH A HELPER FUNCTION
Check if a cell is valid by encapsulating the logic in its own `is_valid()` function. 
Beyond grids, this idea can be useful whenever you need to validate something before using it.

## Practice Problems!

###  Problem Set 1 - Movement

Problem 1 - Chess Moves

You are given the following Chess pieces: 
	• Knight - jumps in an L-shape, going one cell in one direction, and 2 in the other, even with pieces in between.
	• King - can go to any adjacent cell, including diagonals.
	• Queen - can go to any number of cells in any directions, including diagonals but cannot go through occupied cells.

You are given 3 inputs:
	• board, an n×n binary grid, where 0 denotes and empty cell, and 1 denotes an occupied cell (the piece occupying the cell at this time is irrelevant). 
	• piece - pick one: "king", "knight", or "queen".
	• r & c - where 0 ≤ r < n and  0 ≤ c < n, and (r,c) is an unoccupied position on the board.

Return a list of all the unoccupied cells in board that can be reached by the given piece in one move starting from [r,c]. The order of the output cells  does not matter.

Approach: 
This problem can be solved using the directions array reusable idea. For each piece type, we must define its possible moves and check if each of those moves are valid (within bounds and unoccupied).

For the knight and king, checking for valid cells is easy because we just check  one step in each direction.
For the queen, we continue searching in a direction until we:
Hit the cell boundary
Hit an occupied cell.

We can include a validation helper to check if a cell is valid and add it to 
"
"








Knight's Tour Problem 
Wiki - https://en.wikipedia.org/wiki/Knight%27s_tour
Game - https://www.maths-resources.com/knights/
GfG Solution - https://www.geeksforgeeks.org/dsa/the-knights-tour-problem/




