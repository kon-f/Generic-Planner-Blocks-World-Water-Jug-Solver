# Generic Planner – Blocks World & Water Jug Solver

A small Python project demonstrating state-space search, BFS-based planning, and generic problem modeling. Implements two classic AI planning problems: **Blocks World** and the **Water Jug puzzle**.

---

## 📌 Overview
This project implements a generic-style planner that can solve different problems by modifying only the problem definitions (initial state, goal state, action generation), without changing the core search algorithm.

Included solvers:
1. **Blocks World Planner** – stack manipulation using BFS
2. **Water Jug Puzzle Solver** – find a sequence of pouring actions to reach a target water amount

Both use:
- Breadth-First Search (BFS)
- Hashable, immutable state representations
- Parent pointers for reconstructing solution paths
- Interactive CLI prompts

---

## 🧠 Features
- Generic BFS planning structure
- State hashing & duplicate detection
- Action generation functions
- State transition modeling
- Full solution path reconstruction
- Pure Python (no external dependencies)

---

## 🧱 1. Blocks World Planner

### 🔹 Description
The classic AI planning problem where blocks are arranged in stacks. The goal is to reach a target configuration using valid moves.

### 🔹 How it works
- Each stack is represented as a list.
- A state is a list of stacks.
- The planner can move the top block of one stack onto another.
- BFS ensures the shortest path is found.

### 🔹 Example
Initial state:
```python
[['A', 'B'], ['C'], []]
```
Goal state:
```python
[['C', 'B', 'A'], [], []]
```
The planner prints the intermediate states that lead to the solution.

---

## 💧 2. Water Jug Puzzle Solver

### 🔹 Description
Given multiple jugs with fixed capacities, the goal is to reach a state where one jug contains exactly a target amount of water.

### 🔹 How it works
- States are tuples representing the water levels.
- BFS explores moves:
  - Pour from one jug to another
  - Fill a jug
- Once a jug reaches the target amount, the solver reconstructs the path.

### 🔹 Example
Capacities:
```python
(4, 3)
```
Initial state:
```python
(0, 0)
```
Goal:
```
2 liters
```

---

## ▶️ How to Run
Run the program:
```bash
python main.py
```
Select a puzzle:
```
1. Blocks World Puzzle
2. Water Pouring Puzzle
3. Exit
```
Follow the prompts to enter the initial and goal states.

---

## 📁 Project Structure
```
.
├── main.py                # Menu and program entry point
├── blocks_world.py        # Blocks World BFS planner
├── water_jugs.py          # Water Jug BFS solver
├── LICENSE
└── README.md
```
(Adjust names if your scripts differ.)

---

## 📚 Concepts Demonstrated
- Breadth-First Search (BFS)
- State-space search
- Classical planning
- Successor/state modeling
- Hashable state representations
- Path reconstruction

---

## 🚀 Future Improvements
- Return action sequences instead of only states
- Add more planning domains (8-puzzle, Hanoi, etc.)
- Add heuristics (A*) for faster search
- Improved input validation

---

## 📝 License
MIT License

---

## 🙋‍♂️ Author
Developed as part of an academic assignment and shared as a demonstration of Python problem-solving and planning algorithms.
