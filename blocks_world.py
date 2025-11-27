from collections import deque

class BlocksWorldPlanner:
    def __init__(self, initial_state, goal_state):
        self.initial_state = initial_state
        self.goal_state = goal_state

    def is_goal_state(self, state):
        return state == self.goal_state

    def actions(self, state):
        possible_actions = []
        for i, stack in enumerate(state):
            if not stack:
                continue
            block_to_move = stack[-1]
            for j, other_stack in enumerate(state):
                if i != j:
                    possible_actions.append((block_to_move, i, j))
        return possible_actions

    def result(self, state, action):
        block_to_move, from_stack, to_stack = action
        new_state = [list(stack) for stack in state]
        new_state[to_stack].append(new_state[from_stack].pop())
        return new_state

    def plan(self):
        explored_states = {}
        frontier = `([(self.initial_state, [])])

        while frontier:
            state, actions_taken = frontier.popleft()
            if self.is_goal_state(state):
                return actions_taken
            state_key = tuple(map(tuple, state))
            if state_key in explored_states:
                continue
            explored_states[state_key] = True

            for action in self.actions(state):
                new_state = self.result(state, action)
                frontier.append((new_state, actions_taken + [new_state]))

        return None

def parse_blocks_world_input():
    while True:
        try:
            initial_state = input("Enter the initial state as a list of lists (e.g., [['1', '0', '3'], ['2', '4'], []]): ")
            goal_state = input("Enter the goal state as a list of lists (e.g., [['0', '1', '2', '3', '4'], [], []]): ")

            initial_state = eval(initial_state)
            goal_state = eval(goal_state)

            # Check if the number of stacks is the same in initial and goal states
            if len(initial_state) != len(goal_state):
                raise ValueError("The number of stacks in the initial and goal states must be the same.")

            # Check if the total number of blocks is the same in initial and goal states
            if sum(len(stack) for stack in initial_state) != sum(len(stack) for stack in goal_state):
                raise ValueError("The total number of blocks in the initial and goal states must be the same.")

            # Check if all blocks in the initial state are present in the goal state
            goal_blocks = set(block for stack in goal_state for block in stack)
            initial_blocks = set(block for stack in initial_state for block in stack)
            if not initial_blocks.issubset(goal_blocks):
                raise ValueError("The blocks in the initial state must be a subset of the blocks in the goal state.")

            return initial_state, goal_state

        except ValueError as e:
            print(f"Error: {e}. Please enter valid initial and goal states.") 