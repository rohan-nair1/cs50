import copy

# A simple map of connected rooms (Dictionary mapping a room to a Set of neighbors)
MAZE = {
    "Start": {"Hallway"},
    "Hallway": {"Start", "Kitchen", "Locked Room"},
    "Kitchen": {"Hallway", "Exit"},
    "Locked Room": {"Hallway"},
    "Exit": {"Kitchen"}
}

class Node:
    def __init__(self, state, parent):
        self.state = state
        self.parent = parent

def test_your_skills():
    explored = set()

    # TODO 2: Create a starting Node where state is "Start" and parent is None.
    start_node = Node(state="Start", parent=None)

    # TODO 3: Create a second Node where state is "Hallway" and parent is start_node.
    # Then add "Start" and "Hallway" to your 'explored' set.
    second_node = Node(state="Hallway",parent=start_node)

    explored.add("Start")
    explored.add("Hallway")

    # TODO 4: Write a function 'count_steps(node)' using RECURSION that traces 
    # backwards using 'node.parent' and returns how many steps it took to get there.
    # (Hint: If node.parent is None, return 0. Otherwise, return 1 + count_steps(node.parent))
    def count_steps(node):
        if node.parent is None:
            return 0
        return 1 + count_steps(node.parent)

    # --- TEST CHECKS (Do not edit below this line) ---
    assert isinstance(explored, set), "TODO 1 failed: explored must be a set"
    assert start_node.state == "Start" and start_node.parent is None, "TODO 2 failed"
    assert second_node.parent == start_node and "Hallway" in explored, "TODO 3 failed"
    assert count_steps(second_node) == 1, "TODO 4 failed"
    print("All tests passed! You are 100% ready for CS50AI Project 0.")

test_your_skills()
