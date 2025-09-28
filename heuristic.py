def manhattan_distance(pos1, pos2):
    return abs(pos1[0] - pos2[0]) + abs(pos1[1] - pos2[1])

def is_deadlock_state(state):
    for (x, y) in state.positions_of_boxes:
        # Cutia e deja pe un target, nu poate fi în deadlock
        if (x, y) in state.targets:
            continue 

        # Verificare colțuri (sus/stânga, sus/dreapta, jos/stânga, jos/dreapta)
        is_corner = ((x == 0 or state.map[x-1][y] == 1) and (y == 0 or state.map[x][y-1] == 1)) or \
                    ((x == 0 or state.map[x-1][y] == 1) and (y == state.width-1 or state.map[x][y+1] == 1)) or \
                    ((x == state.length-1 or state.map[x+1][y] == 1) and (y == 0 or state.map[x][y-1] == 1)) or \
                    ((x == state.length-1 or state.map[x+1][y] == 1) and (y == state.width-1 or state.map[x][y+1] == 1))
        

        if is_corner:
            # Cutia este intr-o poziție moartă si aceasta nu este un target
            return True

     # Nu am găsit niciun deadlock
    return False


def simple_heuristic(state):
    total = 0
    box_positions = list(state.positions_of_boxes.keys())
    target_positions = state.targets.copy()
    used_targets = set()

    # 1. Distanță cutii - ținte
    for box in box_positions:
        if box in target_positions:
            if box in used_targets:
                continue
            used_targets.add(box)
            continue

        distances = [(manhattan_distance(box, target), target)
                     for target in target_positions if target not in used_targets]
        if distances:
            dmin, best_target = min(distances)
            total += dmin
            used_targets.add(best_target)

    # 2. Distanță player - cutie care nu e pe target
    player_pos = (state.player.x, state.player.y)
    moveable_boxes = [b for b in box_positions if b not in target_positions]
    if moveable_boxes:
        # Aduna distanta pana la cutia cea mai apropiata care nu e pe target
        player_to_box = min(manhattan_distance(player_pos, b) for b in moveable_boxes)
        total += player_to_box * 0.5

    # 3. Verificare deadlock
    if is_deadlock_state(state):
        total += 1000
    
    # 4. Penalizare pentru cutiile care sunt scoase de pe targeturi
    for target in state.targets:
        if state.map[target[0]][target[1]] != 2:
            # Targetul este liber - o cutie a fost scoasă
            total += 20

    return total