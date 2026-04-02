colors = ["Red", "Green", "Blue", "Yellow"]

districts = [
    "Adilabad", "Karimnagar", "Warangal", "Khammam", "Nalgonda",
    "Mahabubnagar", "Rangareddy", "Hyderabad", "Medak"
]

neighbors = {
    "Adilabad": ["Karimnagar"],
    "Karimnagar": ["Adilabad", "Warangal"],
    "Warangal": ["Karimnagar", "Khammam"],
    "Khammam": ["Warangal", "Nalgonda"],
    "Nalgonda": ["Khammam", "Mahabubnagar"],
    "Mahabubnagar": ["Nalgonda", "Rangareddy"],
    "Rangareddy": ["Mahabubnagar", "Hyderabad", "Medak"],
    "Hyderabad": ["Rangareddy"],
    "Medak": ["Rangareddy"]
}

assignment = {}


def is_valid(district, color):
    for neighbor in neighbors[district]:
        if neighbor in assignment and assignment[neighbor] == color:
            return False
    return True


def backtrack():
    if len(assignment) == len(districts):
        return True

    for d in districts:
        if d not in assignment:
            for color in colors:
                if is_valid(d, color):
                    assignment[d] = color
                    if backtrack():
                        return True
                    del assignment[d]
            return False


backtrack()

print("\nTelangana Map Coloring:")
for d in assignment:
    print(d, "->", assignment[d])