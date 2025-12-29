"""
reading a maze from a text file
"""


def read_maze(file_name):
    """
    reads a maze stored in a text file and returns a 2d list
    containing the maze representation
    :param file_name:
    :return:
    """

    try:
        with open(file_name) as f:
            maze = [[char for char in line.strip("\n")] for line in f]
            num_cols_top_row = len(maze[0])
            for row in maze:
                if len(row) != num_cols_top_row:
                    print("the maze is not rectangular")
                    raise SystemExit
            return maze

    except OSError:
        print("there is a problem with the file you have selected.")
        raise SystemExit


if __name__ == "__main__":
    maze = read_maze("mazes/challenge_maze.txt")
    for row in maze:
        print(row)