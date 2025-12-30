"""
a star algorithm
uses a priority queue containing f-values and (i, j) tuples along
with dictionaries for predecessors and g-values
"""

from helpers import *
from read_maze import read_maze
from priority_queue import PriorityQueue


def heuristic(a, b):
    """
    calculates the Manhattan distance between two pairs of grid coordinates
    "h value"
    """
    x1, y1 = a
    x2, y2 = b
    return abs(x1 - x2) + abs(y1 - y2)


def a_star(maze, start, goal):
    # create and add start pos to priority queue and predecessors
    pq = PriorityQueue()
    pq.put(start, 0)  # actual heuristic value not important bc only thing in pq
    predecessors = {start: None}
    g_values = {start: 0}

    # while pq is not empty, keep looping
    while not pq.is_empty():
        current = pq.get()

        # if reached goal, done and return path
        if current == goal:
            return get_path(predecessors, start, goal)

        # else, add untouched neighbors to pq and predecessors with weight [g-value + h-value]
        for direction in ["up", "right", "down", "left"]:
            row_offset, col_offset = offsets[direction]
            neighbor = (current[0] + row_offset, current[1] + col_offset)
            if is_legal_pos(maze, neighbor) and neighbor not in g_values:
                new_cost = g_values[current] + 1
                g_values[neighbor] = new_cost
                f_value = new_cost + heuristic(neighbor, goal)
                pq.put(neighbor, f_value)
                predecessors[neighbor] = current

    # if it gets to this point, no valid path
    return None


if __name__ == "__main__":
    # test 1
    maze = [[0] * 3 for row in range(3)]
    start_pos = (0, 0)
    goal_pos = (2, 2)
    result = a_star(maze, start_pos, goal_pos)
    assert result == [(0, 0), (0, 1), (0, 2), (1, 2), (2, 2)]

    # test 2
    maze = read_maze("mazes/mini_maze_bfs.txt")
    start_pos = (0, 0)
    goal_pos = (2, 2)
    result = a_star(maze, start_pos, goal_pos)
    assert result == [(0, 0), (1, 0), (1, 1), (1, 2), (2, 2)]

    # test 3
    maze = read_maze("mazes/mini_maze_bfs.txt")
    start_pos = (0, 0)
    goal_pos = (3, 3)
    result = a_star(maze, start_pos, goal_pos)
    assert result is None
