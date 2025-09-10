"""
CMPS 6100  Lab 2
Author: Morgan Lyon
"""

## Add any imports here
import random
rooms = []
descriptions = []
exits = []
##
map = "nola-bar-crawl.txt"
f = open(map)
for line in f:
    line = line.strip()
    if (line[0] == "#"):
        continue
    tokens = line.split(":")
    if(len(tokens) == 3):
        name = tokens[1].strip()
        rooms.append(name)
        description = tokens[2].strip()
        descriptions.append(description)
    
    elif(len(tokens) == 5):
        tokens = line.split(":")
        west = int(tokens[1].strip())
        north = int(tokens[2].strip())
        east = int(tokens[3].strip())
        south = int(tokens[4].strip())
        exits.append([west, north, east, south])
f.close()

player_room = 0

portkey_room = random.choice([i for i in range(len(rooms)) if i != 0])
ghost_room = random.choice([i for i in range(len(rooms)) if i not in (0, portkey_room)])

print("You are in {}".format(rooms[player_room]))
print("{}".format(descriptions[player_room]))

DIRECTIONS = ["W", "N", "E", "S"]

def show_room_and_exits(current_room, exits, rooms, descriptions, discovered):
    print("\nYou are in {}".format(rooms[current_room]))
    print(descriptions[current_room])

    room_exits = exits[current_room]
    available = {d: r for d, r in zip(DIRECTIONS, room_exits) if r != -1}

    print("Available exits:")
    for d, r in available.items():
        if r in discovered:
            print("{} → {}".format(d, rooms[r]))
        else:
            print("{} → Unknown".format(d))

def ask_for_exit(current_room, exits, rooms, descriptions, discovered):
    show_room_and_exits(current_room, exits, rooms, descriptions, discovered)
    room_exits = exits[current_room]
    available = {d: r for d, r in zip(DIRECTIONS, room_exits) if r != -1}
    while True:
        choice = input("Which direction do you want to go? (W/N/E/S or Q to quit): ").strip().upper()
        if choice in ("Q", "QUIT"):
            print("Goodbye!")
            raise SystemExit
        if choice in available:
            return available[choice]
        print("Invalid choice. Pick one of: {}".format(", ".join(available.keys())))

def move_ghost(ghost_room, exits):
    neighbors = [r for r in exits[ghost_room] if r != -1]
    if not neighbors:
        return ghost_room 
    return random.choice(neighbors)

player_room = 0
discovered = {player_room} 

while True:
    next_room = ask_for_exit(player_room, exits, rooms, descriptions, discovered)
    player_room = next_room
    discovered.add(player_room)
    if player_room == portkey_room:
        print("\n You found the portkey in {}! They give you a free drink and you contemplate repeating this excursion".format(rooms[player_room]))
        break
    if player_room == ghost_room:
        print("\n An icy wind chills you to the bone... The ghost was enjoying a drink in {}. Game over."
              .format(rooms[player_room]))
        break
    ghost_room = move_ghost(ghost_room, exits)
