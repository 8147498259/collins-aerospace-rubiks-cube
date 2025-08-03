from cube import Cube
import kociemba
from collections import Counter

# The Kociemba solver expects the cube state in a specific string format.
# The order of faces is U, R, F, D, L, B.
FACE_MAP = {
    'U': 'U', 'D': 'D', 'L': 'L', 'R': 'R', 'F': 'F', 'B': 'B'
}

# The color on the center of each face determines the face's identity for the solver.
# Our Cube class: U-W, R-R, F-G, D-Y, L-O, B-B
# Kociemba expects: U-U, R-R, F-F, D-D, L-L, B-B
# We need to map our colors to the solver's expected face names.
COLOR_TO_FACE_MAP = {
    'W': 'U', 'R': 'R', 'G': 'F', 'Y': 'D', 'O': 'L', 'B': 'B'
}

def convert_to_kociemba_string(cube: Cube) -> str:
    """
    Converts our Cube object's state to the string format required by the
    kociemba solver.
    
    The format is a 54-character string representing the colors of the stickers
    in the order U1..U9, R1..R9, F1..F9, D1..D9, L1..L9, B1..B9.
    """
    k_string = ""
    # The order of faces must be U, R, F, D, L, B
    for face_char in ['U', 'R', 'F', 'D', 'L', 'B']:
        face_colors = cube.faces[face_char]
        for row in face_colors:
            for color in row:
                k_string += COLOR_TO_FACE_MAP[color]

    return k_string

def solve(scrambled_cube: Cube) -> str:
    """
    Solves the cube using the Kociemba algorithm.

    Args:
        scrambled_cube: A Cube object in a scrambled state.

    Returns:
        A string containing the sequence of moves to solve the cube.
    """
    try:
        k_string = convert_to_kociemba_string(scrambled_cube)
        solution = kociemba.solve(k_string)
        return solution
    except Exception as e:
        print(f"Error during solving: {e}")
        return "Error: Could not solve cube. Is the state valid?"

def is_solved(cube):
    """Checks if the cube is in the solved state."""
    solved_cube = Cube()
    # Since we replaced the BFS solver, we can't use the get_state_tuple function.
    # Instead, we'll compare the cube's state directly.
    for face in ['U', 'D', 'L', 'R', 'F', 'B']:
        if cube.faces[face] != solved_cube.faces[face]:
            return False
    return True