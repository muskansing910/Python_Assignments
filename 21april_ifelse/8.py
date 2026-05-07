'''
8. Smart Farming Irrigation System

A farming system decides irrigation based on soil moisture, temperature, crop type, and rainfall prediction.

If soil moisture is 30 or below, then check temperature. If temperature is at least 35, then check crop type. If wheat, high water supply; otherwise moderate supply. If temperature is less than 35, moderate supply. If moisture is above 30, then check if it is up to 60. If yes, then check rainfall. If rain expected, delay irrigation; otherwise light irrigation. If moisture is above 60, no irrigation.

Input:
Soil Moisture = 25
Temperature = 36
Crop = wheat

Output:
Irrigation = High Water Supply'''

moisture=int(input("Soil Moisture"))
temp=int(input("Temperature"))
crop=input("Crop")

if moisture<=30:
    if temp>=35:
        if crop=="wheat":
            print("high water supply")
        else:
            print("moderate supply")
    else:
        print("moderate supply")
elif moisture<=60:
    rain=input("Rain Expected (yes or no)").lower()
    if rain=="yes":
        print("delay irrigation")
    else:
        print("light irrigation")
else:
    print("no irrigation")
        