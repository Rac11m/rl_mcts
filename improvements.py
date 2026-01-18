import numpy as np
import random
def grandfather_heuristic(state, move):
    """
    On simule le coup et on regarde le gain immédiat.
    """
    s = state.clone()
    s.do_move(move)
    return len(s.get_moves())

def weighted_move(state, moves, weights):
    """
    Sélectionne un coup selon les poids
    """
    w = []

    for m in moves:
        x, y = m
        w.append(weights[x, y])

    w = np.array(w, dtype=float)

    if w.sum() == 0:
        return random.choice(moves)

    w = w / w.sum()
    return random.choices(moves, weights=w)[0]
