from collections import deque


def split_into_teams(people, conflicts):
    graph = {person: [] for person in people}
    for u, v in conflicts:
        graph[u].append(v)
        graph[v].append(u)

    colors = {}

    for start_node in people:
        if start_node not in colors:
            colors[start_node] = 0
            queue = deque([start_node])

            while queue:
                current = queue.popleft()
                current_color = colors[current]
                next_color = 1 - current_color

                for neighbor in graph[current]:
                    if neighbor not in colors:
                        colors[neighbor] = next_color
                        queue.append(neighbor)
                    elif colors[neighbor] == current_color:
                        return False, [], []

    team_a = [person for person, color in colors.items() if color == 0]
    team_b = [person for person, color in colors.items() if color == 1]

    return True, team_a, team_b


people_1 = ["Ahmed", "Sara", "Omar", "Mona", "Ali"]
conflicts_1 = [
    ("Ahmed", "Sara"),
    ("Sara", "Omar"),
    ("Omar", "Mona"),
    ("Mona", "Ali"),
]

possible, team1, team2 = split_into_teams(people_1, conflicts_1)
print("--- Test 1 ---")
if possible:
    print("Split successful!")
    print("Team 1:", team1)
    print("Team 2:", team2)
else:
    print("Cannot split due to a conflict.")

people_2 = ["Ahmed", "Sara", "Omar"]
conflicts_2 = [
    ("Ahmed", "Sara"),
    ("Sara", "Omar"),
    ("Omar", "Ahmed"),
]

possible, team1, team2 = split_into_teams(people_2, conflicts_2)
print("\n--- Test 2 ---")
if possible:
    print("Split successful!")
    print("Team 1:", team1)
    print("Team 2:", team2)
else:
    print("Cannot split: conflict prevents splitting into two teams.")
