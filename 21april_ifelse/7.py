'''7. Ride Booking Surge Pricing System

A ride booking app calculates fare multiplier based on demand, time, and distance.

If demand is at least 80, then check time. If peak time, then check distance. If distance is at least 10, apply 2x fare; otherwise 1.5x. If not peak time, then check if demand is at least 90. If yes, 1.8x; otherwise 1.3x. If demand is less than 80, then check if demand is at least 50. If yes, then if peak time, apply 1.2x; otherwise normal fare. If demand is below 50, normal fare.

Input:
Demand = 85
Time = peak
Distance = 12

Output:
Fare Multiplier = 2x Fare'''

demand=int(input("Demand ="))
time=input("Time:")
distance=int(input("Distance"))

if demand>=80:
   if time=="peak":
       if distance>=10:
           print("2x fare")
       else:
           print("1.5x fare")
   else:
       if demand>=90:
           print("1.8x fare")
       else:
           print("1.3x fare")
else:
    if demand>=50:
        if time=="peak":
            print("1.2x fare")
        else:
            print("normal fare")
    else:
        print("normal fare")