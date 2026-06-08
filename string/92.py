
==========================================================================================================================
#92 Check if two strings are pq-balanced. S1 = "pqqp", S2 = "qpqp" Example dependent on specific "pq-balanced" definition

s1 = input("enter first string: ")
s2 = input("enter second string: ")

p1 = q1 = 0
p2 = q2 = 0

for ch in s1:
    if ch == 'p':
        p1 += 1
    elif ch == 'q':
        q1 += 1

for ch in s2:
    if ch == 'p':
        p2 += 1
    elif ch == 'q':
        q2 += 1

if p1 == p2 and q1 == q2:
    print("pq-balanced")
else:
    print("not pq-balanced")
        
