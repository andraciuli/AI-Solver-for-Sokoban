from sokoban.map import Map
from sokoban.moves import moves_meaning
from sokoban.moves import LEFT, RIGHT, UP, DOWN, BOX_LEFT, BOX_RIGHT, BOX_UP, BOX_DOWN
from search_methods.heuristic import simple_heuristic
from collections import defaultdict


def lrta_star(start_state: Map):
    H = {}
    Result = {}
    visit_counts = defaultdict(int)

    sprev = None
    aprev = None

    current = start_state.copy()
    path = [current.copy()]

    while not current.is_solved():
        state_key = str(current)
        # Incrementăm contorul de vizite pentru starea curentă
        visit_counts[state_key] += 1

        # Inițializare euristică dacă e stare nouă
        if state_key not in H:
            H[state_key] = simple_heuristic(current)

        # Dacă avem stare anterioară și acțiune anterioară, învățăm
        if sprev is not None and aprev is not None:
            Result[(sprev, aprev)] = current
            min_cost = float('inf')

            for move in sprev.filter_possible_moves():
                neighbor = sprev.copy()
                neighbor.apply_move(move)
                neighbor_key = str(neighbor)

                # Verificăm dacă vecinul a fost vizitat
                if neighbor_key not in H:
                    H[neighbor_key] = simple_heuristic(neighbor)

                # Calculăm costul pentru mutarea curentă in functie de vizitele anterioare
                cost = 1 + H[neighbor_key] + 0.5 * visit_counts[neighbor_key]
                
                if cost < min_cost:
                    min_cost = cost

            H[str(sprev)] = min_cost

        # Alegem următoarea mutare
        best_cost = float('inf')
        best_move = None
        best_result = None

        # Iterăm prin toate mutările posibile
        for move in current.filter_possible_moves():
            neighbor = current.copy()
            # Aplicăm mutarea pentru a obține starea vecină
            neighbor.apply_move(move)
            neighbor_key = str(neighbor)

            Result[(current, move)] = neighbor

            if neighbor_key not in H:
                H[neighbor_key] = simple_heuristic(neighbor)

            # Calculăm costul pentru mutarea curentă in functie de vizitele anterioare
            cost = 1 + H[neighbor_key] + 0.5 * visit_counts[neighbor_key]
        

            if move in [BOX_LEFT, BOX_RIGHT, BOX_UP, BOX_DOWN]:
                # verificăm dacă este undo (= pull)
                player_pos = (current.player.x, current.player.y)
                opposite_pos = current.player.get_opposite_position(move - 4)

                if opposite_pos in current.positions_of_boxes:
                    # e un pull, penalizează
                    cost += 2

            # Verificăm dacă costul este mai mic decât cel mai bun cost găsit
            # și actualizăm mutarea și rezultatul
            if cost < best_cost:
                best_cost = cost
                best_move = move
                best_result = neighbor

        if best_result is None:
            print("[ERROR] Deadlock or no valid moves.")
            break

        sprev = current.copy()
        aprev = best_move

        current = best_result
        
        path.append(current)

    return path

