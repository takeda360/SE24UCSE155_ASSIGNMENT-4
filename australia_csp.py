colors = ["Red", "Green", "Blue"]

states = ["WA", "NT", "SA", "Q", "NSW", "V", "T"]

neighbors = {
    "WA": ["NT", "SA"],
    "NT": ["WA", "SA", "Q"],
    "SA": ["WA", "NT", "Q", "NSW", "V"],
    "Q": ["NT", "SA", "NSW"],
    "NSW": ["Q", "SA", "V"],
    "V": ["SA", "NSW"],
    "T": []
}

assignment = {}


def is_valid(state, color):
    for neighbor in neighbors[state]:
        if neighbor in assignment and assignment[neighbor] == color:
            return False
    return True


def backtrack():
    if len(assignment) == len(states):
        return True

    for state in states:
        if state not in assignment:
            for color in colors:
                if is_valid(state, color):
                    assignment[state] = color
                    if backtrack():
                        return True
                    del assignment[state]
            return False


backtrack()

print("\nAustralia Map Coloring:")
for state in assignment:
    print(state, "->", assignment[state])