# CRIME ALERT MONITORING SYSTEM

risk = 0

print("======================================")
print("   CRIME ALERT MONITORING SYSTEM")
print("======================================")

print("\nSelect Area Type")
print("1. School Zone")
print("2. Market")
print("3. Highway")
print("4. Residential")
print("5. Isolated Area")

area = int(input("Enter choice: "))

hour = int(input("\nEnter Current Hour (0-23): "))

weapon = input("Weapon Detected? (yes/no): ")
mask = input("Masked Person Detected? (yes/no): ")
movement = input("Suspicious Movement? (yes/no): ")
crowd = input("Crowd Gathering? (yes/no): ")

print("\n----------------------------------")
print("     ANALYZING THREATS...")
print("----------------------------------")



match area:

    case 1:
        risk += 10
        print("School Zone Detected")

    case 2:
        risk += 20
        print("Market Area Detected")

    case 3:
        risk += 30
        print("Highway Area Detected")

    case 4:
        risk += 15
        print("Residential Area Detected")

    case 5:
        risk += 40
        print("Isolated Area Detected")

    case _:
        print("Invalid Area")



if hour >= 22 or hour <= 4:
    risk += 40
    print("Late Night High Risk")

elif hour >= 18:
    risk += 20
    print("Evening Medium Risk")

else:
    risk += 10
    print("Daytime Low Risk")



if weapon == "yes":
    risk += 30
    print("Weapon Alert Detected")

if mask == "yes":
    risk += 20
    print("Masked Person Alert")

if movement == "yes":
    risk += 15
    print("Suspicious Movement Detected")

if crowd == "yes":
    risk += 10
    print("Unusual Crowd Gathering")



print("\n==================================")
print("      FINAL CRIME REPORT")
print("==================================")

print("Total Crime Risk Score =", risk)



if risk <= 30:
    print("ALERT LEVEL : SAFE")

elif risk <= 60:
    print("ALERT LEVEL : WARNING")

elif risk <= 90:
    print("ALERT LEVEL : DANGER")

else:
    print("ALERT LEVEL : CRITICAL")
    print("Police Alert Activated")



if weapon == "yes" and mask == "yes":
    print("HIGHLY SUSPICIOUS ACTIVITY DETECTED")




threat = (risk / 150) * 100

print("Threat Percentage =", int(threat), "%")




print("\nThreat Meter :")

bars = risk // 10

for i in range(bars):
    print("#", end="")

print()


print("\n==================================")
print(" MONITORING COMPLETED SUCCESSFULLY")
print("==================================")