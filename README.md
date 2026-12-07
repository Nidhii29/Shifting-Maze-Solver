# The Shifting Dungeon — Procedural AI Maze Game

An arcade-style browser maze game powered by **Python (Flask)** and classical AI search algorithms (**IDDFS** and **A\***), where dungeon walls dynamically shift every few seconds while guaranteeing a valid path to the exit.

### AI & Game Mechanics
* **Uninformed Search Validation (IDDFS):** Uses Iterative Deepening Depth-First Search (`is_maze_solvable_iddfs`) to validate every procedurally generated grid, guaranteeing a solvable shortest path within a bounded depth limit ($O(bd)$ space complexity).
* **Informed Heuristic Search (A\*):** Implements A* pathfinding (`is_maze_solvable_astar`) with a Manhattan distance heuristic ($f(n) = g(n) + h(n)$) and a priority queue (`heapq`) for heuristic solvability benchmarking.
* **Dynamic Board Mutation:** Regenerates maze walls asynchronously via `/shift` POST requests across three difficulty tiers (**Easy**, **Medium**, **Hard**) with animated countdown timers and collision-safe player repositioning.

### Tech Stack
* **Backend & AI Logic:** Python, Flask, `heapq`
* **Frontend:** HTML5, CSS3 Grid & Keyframe Animations, Vanilla JavaScript

### Local Setup
1. **Clone the repository:**
   `git clone https://github.com/Nidhii29/Shifting-Maze-Solver.git`
   `cd Shifting-Maze-Solver`

2. **Install Flask and run the server:**
   `pip install flask`
   `python app.py`

3. **Play in your browser:**
   Open `http://127.0.0.1:8080` and use the arrow keys to reach the goal before the dungeon shifts.
