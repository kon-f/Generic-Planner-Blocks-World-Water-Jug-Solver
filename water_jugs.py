from collections import deque

class WJState:
    def __init__(self, jugs, parent=None, action="Initial"):
        self.jugs = jugs
        self.parent = parent
        self.action = action

    def __eq__(self, other):
        return self.jugs == other.jugs

    def __hash__(self):
        return hash(str(self.jugs))

    def __str__(self):
        return str(self.action) + ':\t' + str(self.jugs)

    def __repr__(self):
        return str(self)            
    
    
class WaterJugsSolver:
    def __init__(self, capacities, initial_state, goal_amount):
        self.capacities = capacities
        self.initial_state = initial_state
        self.goal_amount = goal_amount

    def successors(self, state):
        successors = []
        for i, jug in enumerate(state.jugs):
            for j, other_jug in enumerate(state.jugs):
                if i != j:
                    # Pour water from jug i to jug j
                    pour_amount = min(jug, self.capacities[j] - other_jug)
                    if pour_amount > 0:
                        new_jugs = list(state.jugs)
                        new_jugs[i] -= pour_amount
                        new_jugs[j] += pour_amount
                        new_state = WJState(tuple(new_jugs), parent=state, action=f"Pour from {i+1} to {j+1}")
                        successors.append(new_state)
 
                    # Fill jug j (if not already full)
                    if other_jug < self.capacities[j]:
                        fill_amount = min(self.capacities[j] - other_jug, jug)
                        new_jugs = list(state.jugs)
                        new_jugs[i] -= fill_amount
                        new_jugs[j] += fill_amount
                        new_state = WJState(tuple(new_jugs), parent=state, action=f"Fill {j+1}")
                        successors.append(new_state)
        return successors



    def solve(self):
        initial_state = WJState(tuple(self.initial_state))  # Initialize with the initial state
        queue = deque([initial_state])
        visited = set()
    
        while queue:
            current_state = queue.popleft()
            
            # Check if any jug contains the desired amount of water
            if self.goal_amount in current_state.jugs:
                return self.extract_solution(current_state)
            
            visited.add(current_state)
            successors = self.successors(current_state)
            for successor in successors:
                if successor not in visited and successor not in queue:
                    queue.append(successor)
    
        return "No solution found."
    
    def extract_solution(self, final_state):
        solution_path = []
        current_state = final_state
        
        while current_state is not None:
            solution_path.append(current_state)
            current_state = current_state.parent
        
        return reversed(solution_path)    
    

def water_jugs_puzzle():
    while True:
        try:
            # Ask the user for the inputs
            capacities = tuple(map(int, input("Enter the capacities of the three jugs, separated by commas: ").split(",")))
            initial_state = tuple(map(int, input("Enter the initial state of each jug, separated by commas: ").split(",")))
            goal_amount = int(input("Enter the target volume: "))
                        
            # Check if negative numbers were inputted 
            # Also make sure at least two jugs have a positive capacity and if the sum of initial states is greater than or equal to the goal_amount
            if sum(initial_state) < goal_amount or sum(1 for x in capacities if x > 0) < 2 or any(x < 0 for x in capacities) or any(x < 0 for x in initial_state) or goal_amount < 0:
                print("Invalid input. Please make sure at least two jugs have a positive capacity and the sum of initial states is greater than or equal to the goal amount. Also negative numbers are not accepted.")
            # Make sure initial states <= capacities
            elif any(initial > capacity for initial, capacity in zip(initial_state, capacities)):
                print("Invalid input. Initial state cannot exceed jug capacities.")
                continue
            else:
                 break  # Break the loop if inputs are valid
        except ValueError:
            print("Invalid input. Please enter integer values only.")

    # Create the solver object
    solver = WaterJugsSolver(capacities, initial_state, goal_amount)

    # Solve the problem
    solution = solver.solve()

    # Print the solution
    if solution == "No solution found.":
        print("No solution found.")
    else:
        print("Solution steps:")
        for step in solution:
            print(step)    