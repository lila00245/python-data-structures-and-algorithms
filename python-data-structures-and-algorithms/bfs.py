"""
BFS maze solver
the queue contains positions as (row, column) tuples.
predecessors are kept in a dictionary.
"""

from helpers import *
from read_maze import read_maze
from queue_ll import Queue


def bfs(maze, start, goal):
    # create queue and predecessors
    queue = Queue()
    queue.enqueue(start)
    predecessors = {start: None}

    # repeat until queue is empty
    while not queue.is_empty():
        current = queue.dequeue()

        # is this the goal? if yes, we are done
        if current == goal:
            return get_path(predecessors, start, goal)

        # else, push undiscovered neighbors and update predecessors
        for direction in ["up", "right", "down", "left"]:
            row_offset, col_offset = offsets[direction]
            neighbor = (current[0] + row_offset, current[1] + col_offset)

            if is_legal_pos(maze, neighbor) and neighbor not in predecessors:
                queue.enqueue(neighbor)
                predecessors[neighbor] = current

    # if queue is empty, and we have not reached goal, no valid path
    return None


if __name__ == "__main__":
    # test 1
    maze = [[0] * 3 for row in range(3)]
    start_pos = (0, 0)
    goal_pos = (2, 2)
    result = bfs(maze, start_pos, goal_pos)
    assert result == [(0, 0), (0, 1), (0, 2), (1, 2), (2, 2)]

    # test 2
    maze = read_maze("mazes/mini_maze_bfs.txt")
    start_pos = (0, 0)
    goal_pos = (2, 2)
    result = bfs(maze, start_pos, goal_pos)
    assert result == [(0, 0), (1, 0), (1, 1), (1, 2), (2, 2)]

    # test 3
    maze = read_maze("mazes/mini_maze_bfs.txt")
    start_pos = (0, 0)
    goal_pos = (3, 3)
    result = bfs(maze, start_pos, goal_pos)
    assert result is None
