'''
=====================================================================
QUESTION 7: CRICKET PLAYER PERFORMANCE ANALYSIS
===============================================

A cricket academy wants to analyze player performance.
Each player's information is stored as a tuple.

Tuple Format:
(player_id, player_name, runs_scored)

Requirements:

1. Read N player records from the user and store them as tuples in a list.
2. Display all player records.
3. Find and display the player who scored the highest runs.
4. Find and display the player who scored the lowest runs.
5. Calculate and display the total runs scored by all players.
6. Calculate and display the average runs scored.
7. Display players who scored more than 50 runs.
=====================================================================
'''

n = int(input("Enter number of players: "))

players = []

for i in range(n):
    print("\nEnter details of Player", i + 1)

    player_id = int(input("Enter Player ID: "))
    player_name = input("Enter Player Name: ")
    runs_scored = int(input("Enter Runs Scored: "))

    players.append((player_id, player_name, runs_scored))

# Display all player records
print("\nAll Players:")
for i in players:
    print(i)

# Highest scorer
highest = players[0]

for i in players:
    if i[2] > highest[2]:
        highest = i

print("\nHighest Scorer:")
print(highest)

# Lowest scorer
lowest = players[0]

for i in players:
    if i[2] < lowest[2]:
        lowest = i

print("\nLowest Scorer:")
print(lowest)

# Total runs
total_runs = 0

for i in players:
    total_runs += i[2]

print("\nTotal Runs:")
print(total_runs)

# Average runs
average_runs = total_runs / len(players)

print("\nAverage Runs:")
print(average_runs)

# Players scoring more than 50 runs
print("\nPlayers Scoring More Than 50 Runs:")

found = False

for i in players:
    if i[2] > 50:
        print(i)
        found = True

if found == False:
    print("No player scored more than 50 runs.")