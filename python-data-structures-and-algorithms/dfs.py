"""
DFS maze solver
the stack contains positions as (row, column) tuples.
predecessors are kept in a dictionary.
"""

from helpers import offsets, is_legal_pos, get_path
from stack import Stack
from read_maze import read_maze


def dfs(maze, start, goal):
    # stack: [start_pos] and predecessors: {start_pos: None}
    stack = Stack()
    stack.push(start)
    predecessors = {start: None}

    # repeat until stack is empty
    while not stack.is_empty():
        
        # pop stack
        current = stack.pop()

        # is this the goal? if yes, we are done
        if current == goal:
            return get_path(predecessors, start, goal)

        # else, push undiscovered neighbors and update predecessors
        for direction in ["up", "right", "down", "left"]:
            row_offset, col_offset = offsets[direction]
            neighbor = (current[0] + row_offset, current[1] + col_offset)
            if is_legal_pos(maze, neighbor) and neighbor not in predecessors:
                stack.push(neighbor)
                predecessors[neighbor] = current

    # if stack is empty, and have not reached goal, no valid path
    return None


if __name__ == "__main__":
    # test 1
    maze = [[0] * 3 for row in range(3)]
    start_pos = (0, 0)
    goal_pos = (2, 2)
    result = dfs(maze, start_pos, goal_pos)
    assert result == [(0, 0), (1, 0), (2, 0), (2, 1), (2, 2)]

    # test 2
    maze = read_maze("mazes/mini_maze_dfs.txt")
    start_pos = (0, 0)
    goal_pos = (2, 2)
    result = dfs(maze, start_pos, goal_pos)
    assert result == [(0, 0), (0, 1), (1, 1), (2, 1), (2, 2)]

    # test 3
    maze = read_maze("mazes/mini_maze_dfs.txt")
    start_pos = (0, 0)
    goal_pos = (3, 3)
    result = dfs(maze, start_pos, goal_pos)
    assert result is None
    
    # test 4
    maze = read_maze("mazes/modest_maze.txt")
    start_pos = (1, 1)
    goal_pos = (8, 8)
    result = dfs(maze, start_pos, goal_pos)
    assert result == [(1, 1), (1, 2), (1, 3), (2, 3), (3, 3), (3, 4), (4, 4), (5, 4), (6, 4), (6, 5), (7, 5), (8, 5), (8, 6), (8, 7), (8, 8)]
