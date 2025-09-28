from sokoban import (
    Box,
    DOWN,
    Map,
    Player
)
import sys
from search_methods.lrta_star import lrta_star
from sokoban.gif import save_images, create_gif
import time
from search_methods.beam_search import beam_search


if __name__ == '__main__':
    if len(sys.argv) != 3:
        print("Usage: python main.py [lrta|beam] map_file.yaml")
        sys.exit(1)

    algorithm = sys.argv[1]
    map_file = sys.argv[2]
    map_path = f'tests/{map_file}'

    crt_map = Map.from_yaml(map_path)

    print(f"Using map: {map_file}")
    print(f"Selected algorithm: {algorithm.upper()}")

    start_time = time.time()

    if algorithm == "lrta*":
        solution = lrta_star(crt_map)
    elif algorithm == "beam-search":
        solution = beam_search(crt_map)
    else:
        print("Invalid algorithm. Choose 'lrta*' or 'beam-search'")
        sys.exit(1)

    duration = time.time() - start_time
    final_state = solution[-1]

    print("\n=== Solution Stats ===")
    print(f"Time to solve: {duration:.4f} seconds")
    print(f"Total states: {getattr(final_state, 'explored_states', '?')}")
    print(f"Total pulls: {getattr(final_state, 'undo_moves', '?')}")

    # output_name = map_file.replace(".yaml", "")
    # save_images(solution, f'images/{algorithm}_{output_name}')
    # create_gif(f'images/{algorithm}_{output_name}', f'{algorithm}_{output_name}.gif', 'images')


