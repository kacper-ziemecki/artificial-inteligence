import _pickle
import os
# getting precomputed q_values
Q_VALUES = {}

def loadQvalues(_DIR):
    with open(os.path.join(os.path.dirname(_DIR), "q_values.pkl"), "rb") as f:
        Q_VALUES = _pickle.load(f)

def agent(obs, config):
    if(not Q_VALUES):
        loadQvalues(config["__raw_path__"])
    board = tuple(obs['board'])
    valid_moves = [c for c in range(config.columns) if obs['board'][c] == 0]
    best_move = max(
        valid_moves,
        key=lambda m: Q_VALUES.get((board, m), 0)
    )
    return best_move