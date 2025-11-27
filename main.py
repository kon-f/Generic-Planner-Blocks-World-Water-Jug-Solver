from blocks_world import parse_blocks_world_input, BlocksWorldPlanner
from water_jugs import water_jugs_puzzle

def main():
    while True:
        print("Welcome to the Puzzle Solver!")
        print("Please select the puzzle you want to solve:")
        print("1. Blocks World Puzzle")
        print("2. Water Pouring Puzzle")
        print("3. Exit")

        choice = input("Enter your choice (1, 2, or 3): ")

        if choice == '1':
            initial_state, goal_state = parse_blocks_world_input()
            planner = BlocksWorldPlanner(initial_state, goal_state)
            plan = planner.plan()
            if plan:
                print("Plan found:")
                for state in plan:
                    print(state)
            else:
                print("No plan found.")
        elif choice == '2':
            water_jugs_puzzle()
        elif choice == '3':
            print("Exiting the program. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")



if __name__ == "__main__":
    main()