from flask import Flask, render_template, jsonify, request
import random
import heapq  # Required for A* Priority Queue

app = Flask(__name__)

DIFFICULTIES = {
    'easy':   {'size': 5, 'wall_chance': 20, 'max_depth': 12},
    'medium': {'size': 5, 'wall_chance': 30, 'max_depth': 16},
    'hard':   {'size': 6, 'wall_chance': 35, 'max_depth': 22}
}

def get_possible_moves(maze, row, col, size):
    moves = []
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    for dr, dc in directions:
        r, c = row + dr, col + dc
        if 0 <= r < size and 0 <= c < size and maze[r][c] == 0:
            moves.append((r, c))
    return moves

# --- ALGORITHM 1: UNINFORMED SEARCH (IDDFS) ---
def depth_limited_search(maze, current, goal, depth, visited, size):
    if current == goal:
        return True
    if depth == 0:
        return False
    visited.add(current)
    for move in get_possible_moves(maze, current[0], current[1], size):
        if move not in visited:
            if depth_limited_search(maze, move, goal, depth - 1, visited, size):
                return True
    visited.remove(current)
    return False

def is_maze_solvable_iddfs(maze, start, goal, max_depth, size):
    """Guarantees shortest path with O(bd) space."""
    for depth in range(max_depth + 1):
        if depth_limited_search(maze, start, goal, depth, set(), size):
            return True
    return False

# --- ALGORITHM 2: INFORMED SEARCH (A*) ---
def manhattan_distance(p1, p2):
    """Heuristic function: Estimate distance to goal."""
    return abs(p1[0] - p2[0]) + abs(p1[1] - p2[1])

def is_maze_solvable_astar(maze, start, goal, size):
    """Uses a heuristic to find the goal faster."""
    pq = [(0, start)]  # (priority, current_node)
    g_score = {start: 0}
    
    while pq:
        _, current = heapq.heappop(pq)
        if current == goal:
            return True
        
        for next_node in get_possible_moves(maze, current[0], current[1], size):
            new_g = g_score[current] + 1
            if next_node not in g_score or new_g < g_score[next_node]:
                g_score[next_node] = new_g
                # f(n) = g(n) + h(n)
                f_score = new_g + manhattan_distance(next_node, goal)
                heapq.heappush(pq, (f_score, next_node))
    return False

def create_valid_maze(settings):
    size = settings['size']
    wall_chance = settings['wall_chance']
    while True:
        maze = [[random.choices([0, 1], weights=[100 - wall_chance, wall_chance])[0] 
                 for _ in range(size)] for _ in range(size)]
        maze[0][0] = 0 
        maze[size-1][size-1] = 0 
        
        # We use IDDFS for validation as it guarantees the shortest possible path [cite: 168]
        if is_maze_solvable_iddfs(maze, (0, 0), (size-1, size-1), settings['max_depth'], size):
            return {"maze": maze, "size": size}

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/shift', methods=['POST'])
def shift_maze():
    data = request.get_json()
    level_name = data.get('level', 'medium')
    settings = DIFFICULTIES.get(level_name, DIFFICULTIES['medium'])
    return jsonify(create_valid_maze(settings))

if __name__ == '__main__':
    app.run(debug=True, port=8080)