'''2.   3.5 marks

A cricket academy wants to analyze player performance. Each player's information is stored as a tuple.

Tuple Format:

(player_id, player_name, runs_scored)

Requirements:

Read N player records from the user and store them as tuples in a list.
Display all player records.
Find and display the player who scored the highest runs.
Find and display the player who scored the lowest runs.
Calculate and display the total runs scored by all players.
Calculate and display the average runs scored.
Display players who scored more than 50 runs.

Test Case:

Input:

Enter number of players: 5

101 Virat 82
102 Rohit 45
103 Gill 120
104 Hardik 38
105 SKY 76

Expected Output:

All Players:
(101, 'Virat', 82)
(102, 'Rohit', 45)
(103, 'Gill', 120)
(104, 'Hardik', 38)
(105, 'SKY', 76)

Highest Scorer:
(103, 'Gill', 120)

Lowest Scorer:
(104, 'Hardik', 38)

Total Runs:
361

Average Runs:
72.2

Players Scoring More Than 50 Runs:
(101, 'Virat', 82)
(103, 'Gill', 120)
(105, 'SKY', 76)
'''
n=int(input("enter the size of tuple "))
l=[]
for i in range(n):
   player_id=int(input("enter id "))
   player_name=input("enter player name")
   runs_scored=input("enter the runs scored")
   player=player_id ,player_name,runs_scored
   l.append(player)
print(l)

highest=l[0]
for i in l:
    if i[2]>highest[2]:
        highest=i
print("Highest Scorer:")
print(highest) 

lowest=l[0]
for i in l:
    if i[2]<lowest[2]:
        lowest=i
print("lowest Scorer:")
print(lowest) 

total=0
for i in l:
    total+=int(i[2])       
print("total" ,total)

ave=total/len(l)
print("average",ave)



