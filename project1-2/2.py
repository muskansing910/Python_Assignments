'''====================================================
        SMART CRIME ALERT MONITORING SYSTEM
====================================================

Select Area Type

1. School Zone
2. Market
3. Highway
4. Residential
5. Isolated Area

Enter Choice : 5

----------------------------------------------------
Area Selected : Isolated Area
High Risk Zone Detected
----------------------------------------------------

Enter Current Time (0-23) : 1

Late Night Activity Detected
Night Risk Increased

----------------------------------------------------

Weapon Detected? (yes/no) : yes
Masked Person Detected? (yes/no) : yes
Suspicious Movement? (yes/no) : yes
Crowd Gathering? (yes/no) : no

----------------------------------------------------
        ANALYZING SECURITY THREATS...
----------------------------------------------------

Weapon Threat Added      +30
Masked Person Alert      +20
Suspicious Movement      +15
Late Night Risk          +40
Area Risk                +40

----------------------------------------------------
         FINAL CRIME ANALYSIS REPORT
----------------------------------------------------

Total Risk Score : 145

Threat Percentage : 96%

ALERT LEVEL : CRITICAL DANGER

POLICE ALERT ACTIVATED
Emergency Response Team Notified
Nearest Patrol Unit Informed

----------------------------------------------------
SPECIAL WARNING:
Highly Suspicious Criminal Activity Detected
Citizens Advised To Stay Alert
----------------------------------------------------

System Status : ACTIVE
Monitoring Completed Successfully

====================================================
         THANK YOU FOR USING THE SYSTEM
====================================================




START

SET risk = 0

DISPLAY "===== CRIME ALERT MONITORING SYSTEM ====="

DISPLAY "Select Area Type"
DISPLAY "1. School Zone"
DISPLAY "2. Market"
DISPLAY "3. Highway"
DISPLAY "4. Residential"
DISPLAY "5. Isolated Area"

INPUT area

DISPLAY "Enter Current Hour (0-23)"
INPUT hour

DISPLAY "Weapon Detected? (yes/no)"
INPUT weapon

DISPLAY "Masked Person Detected? (yes/no)"
INPUT mask

DISPLAY "Suspicious Movement? (yes/no)"
INPUT movement

DISPLAY "Crowd Gathering? (yes/no)"
INPUT crowd


// AREA RISK ANALYSIS

MATCH area

    CASE 1:
        risk = risk + 10
        DISPLAY "School Zone Detected"

    CASE 2:
        risk = risk + 20
        DISPLAY "Market Area Detected"

    CASE 3:
        risk = risk + 30
        DISPLAY "Highway Area Detected"

    CASE 4:
        risk = risk + 15
        DISPLAY "Residential Area Detected"

    CASE 5:
        risk = risk + 40
        DISPLAY "Isolated Area Detected"

    DEFAULT:
        DISPLAY "Invalid Area"

END MATCH


// TIME-BASED CRIME ANALYSIS

IF hour >= 22 OR hour <= 4 THEN
    risk = risk + 40
    DISPLAY "Late Night High Risk"

ELSE IF hour >= 18 THEN
    risk = risk + 20
    DISPLAY "Evening Medium Risk"

ELSE
    risk = risk + 10
    DISPLAY "Daytime Low Risk"

END IF


// SUSPICIOUS ACTIVITY CHECK

IF weapon == "yes" THEN
    risk = risk + 30
    DISPLAY "Weapon Alert Detected"
END IF

IF mask == "yes" THEN
    risk = risk + 20
    DISPLAY "Masked Person Alert"
END IF

IF movement == "yes" THEN
    risk = risk + 15
    DISPLAY "Suspicious Movement Detected"
END IF

IF crowd == "yes" THEN
    risk = risk + 10
    DISPLAY "Unusual Crowd Gathering"
END IF


// ALERT LEVEL DETECTION

DISPLAY "--------------------------------"
DISPLAY "Total Crime Risk Score = ", risk

IF risk <= 30 THEN
    DISPLAY "ALERT LEVEL : SAFE"

ELSE IF risk <= 60 THEN
    DISPLAY "ALERT LEVEL : WARNING"

ELSE IF risk <= 90 THEN
    DISPLAY "ALERT LEVEL : DANGER"

ELSE
    DISPLAY "ALERT LEVEL : CRITICAL"
    DISPLAY "Police Alert Activated"

END IF


// EXTRA SECURITY CHECK

IF weapon == "yes" AND mask == "yes" THEN
    DISPLAY "HIGHLY SUSPICIOUS ACTIVITY DETECTED"
END IF

DISPLAY "===== MONITORING COMPLETED ====="

STOP'''



risk = 0
print("===== CRIME ALERT MONITORING SYSTEM =====")

area=("Select Area Type-1. School Zone\n2. Market")
print( "")
print( "")
print( "3. Highway")
print( "4. Residential")
print( "5. Isolated Area")


