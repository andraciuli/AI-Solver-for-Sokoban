from sokoban.map import Map
from sokoban.moves import moves_meaning
from sokoban.moves import LEFT, RIGHT, UP, DOWN, BOX_LEFT, BOX_RIGHT, BOX_UP, BOX_DOWN
from search_methods.heuristic import simple_heuristic
import heapq
from collections import defaultdict

def beam_search(start_state, beam_width = 10):
    visited = set()
    initial_state = start_state.copy()
    LIST = [(simple_heuristic(initial_state), initial_state, [])]  # (heuristic, state, path)
    visited.add(str(initial_state))

    # Inițializăm contorul de stagnare
    stagnation_count = 0
    best_cost_prev = float('inf')
    MAX_STAGNATION = 10

    visit_counts = defaultdict(int)
    visit_counts[str(initial_state)] += 1

    while LIST:
        Cand_LIST = []

        for _, state, path in LIST:
            if state.is_solved():
                return [start_state] + [s for _, s in path]

            for move in state.filter_possible_moves():
                new_state = state.copy()
                new_state.apply_move(move)
                state_key = str(new_state)

                if state_key not in visited:
                    visited.add(state_key)
                    new_path = path + [(move, new_state)]
                    heuristic = simple_heuristic(new_state)
                    visit_counts[state_key] += 1

                    heapq.heappush(Cand_LIST, (heuristic, new_state, new_path))
                else:
                    # Dacă starea a fost vizitată, adăugăm o penalizare
                    heuristic = simple_heuristic(new_state)
                    visit_counts[state_key] += 10

                    heuristic += visit_counts[state_key]

                    heapq.heappush(Cand_LIST, (heuristic, new_state, path))

        if not Cand_LIST:
            print("No solution found.")
            return [start_state]

        # Sortam lista de candidati in functie de costul euristic si luam beam_width cele mai bune
        LIST = heapq.nsmallest(beam_width, Cand_LIST)

        # Verificam stagnarea
        best_cost_now = LIST[0][0]
        # Daca costul curent este mai mare sau egal cu costul anterior, incrementam contorul de stagnare
        # Inseamna ca nu am gasit o stare mai buna
        if best_cost_now >= best_cost_prev:
            stagnation_count += 1
        else:
            stagnation_count = 0
            # Actualizam costul anterior cu costul curent
            best_cost_prev = best_cost_now

        if stagnation_count >= MAX_STAGNATION:
            LIST = [LIST[0]]  # Restart din starea cea mai bună
            stagnation_count = 0
