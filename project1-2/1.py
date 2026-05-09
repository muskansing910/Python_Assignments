'''mood based music recommendation system 

Here’s the full breakdown of those 4 projects using only match-case, loops, if-else, and operators. You can code each in under 60 lines.

---

1. Happy & Upbeat (Party/Dance)Badtameez Dil – Benny DayalKala Chashma – Badshah, Amar Arshi & Neha KakkarKar Gayi Chull – Badshah & FazilpuriaGalla Goodiyan – Yashita Sharma, Manish Tipu & Shankar MahadevanMauja Hi Mauja – Mika Singh

2. Sad & Emotional (Heartbreak/Soulful)Agar Tum Saath Ho – Alka Yagnik & Arijit SinghChanna Mereya – Arijit SinghTujhe Bhula Diya – Mohit Chauhan & Shekhar RavjianiKabira – Tochi Raina & Rekha BhardwajBekhayali – Sachet Tandon

3. Chill & Relaxed (Vibey/Travel)Shaam – Amit TrivediKhaabon Ke Parindey – Mohit ChauhanIlahi – Arijit SinghDer Lagi Lekin – Shankar MahadevanKho Gaye Hum Kahan – Jasleen Royal & Prateek Kuhad

4. Romantic (Love)Kesariya – Arijit SinghRaataan Lambiyan – Jubin Nautiyal & Asees KaurTum Se Hi – Mohit ChauhanPee Loon – Mohit ChauhanTere Bin – Rahat Fateh Ali Khan



### 1. Mood-Based Music Recommender

Idea: Ask user their mood + time of day, suggest a song/artist.  
Concepts Used: match-case for mood, if-else for time, while loop to ask again.

Flow:
1. while True: loop so user can get multiple recommendations
2. Ask: mood = input("How are you feeling? happy/sad/chill/motivated: ")
3. Ask: time = int(input("Enter hour 0-23: "))
4. Use match mood: to pick base genre
5. Inside each case, use if time < 12: for morning vs else: night to tweak suggestion
6. Ask “Want another? y/n” → if n, break the loop
'''
# Initialize global variables to track session data
playlist_count = 0
recently_played = "None"
user_name = input("Enter your name to start: ")

while True:
    print(f"\n--- Welcome, {user_name}! [Songs Played: {playlist_count}] ---")
    print(f"Recently Played: {recently_played}")
    print("------------------------------------------------")
    
    mood = input("How are you feeling? (happy/sad/angry/chill/romantic/motivational) or 'exit': ").lower()

    if mood == "exit":
        print(f"Thanks for listening, {user_name}! Total songs played: {playlist_count}")
        break

    # Time-based Greeting Logic
    hour = int(input("Enter current hour (0-23): "))
    if 5 <= hour < 12:
        greeting = "Morning Vibes"
    elif 12 <= hour < 17:
        greeting = "Afternoon Groove"
    elif 17 <= hour < 21:
        greeting = "Evening Chill"
    else:
        greeting = "Late Night Melodies"

    print(f"\n Setting the mood for your {greeting}...")

    # Main Music Logic
    match mood:
        case "happy":
            print("1. Badtameez Dil\n2. Kala Chashma\n3. Kar Gayi Chull")
            song_list = ["Badtameez Dil", "Kala Chashma", "Kar Gayi Chull"]
        case "sad":
            print("1. Agar Tum Saath Ho\n2. Channa Mereya\n3. Kabira")
            song_list = ["Agar Tum Saath Ho", "Channa Mereya", "Kabira"]
        case "chill":
            print("1. Shaam\n2. Ilahi\n3. Kho Gaye Hum Kahan")
            song_list = ["Shaam", "Ilahi", "Kho Gaye Hum Kahan"]
        case "romantic":
            print("1. Kesariya\n2. Raataan Lambiyan\n3. Tum Se Hi")
            song_list = ["Kesariya", "Raataan Lambiyan", "Tum Se Hi"]
        case "motivational":
            print("1. Lakshya\n2. Chak De India\n3. Zinda")
            song_list = ["Lakshya", "Chak De India", "Zinda"]
        case "angry":
            print("1. Aarambh Hai Prachand\n2. Sultan Title Track\n3. Zinda (Bhaag Milkha Bhaag)")
            song_list = ["Aarambh Hai Prachand", "Sultan Title Track", "Zinda"]
        case _:
            print("Unknown mood! Try 'happy' or 'chill'.")
            continue

    # Song Selection Logic
    choice = int(input("Choose a song number (1-3): "))
    
    if 1 <= choice <= 3:
        selected_song = song_list[choice - 1]
        print(f"\n Now playing: {selected_song}...")
        
        # Update session stats
        recently_played = selected_song
        playlist_count += 1
        
        # Feedback Loop
        feedback = input("Did you like this recommendation? (y/n): ").lower()
        if feedback == 'y':
            print("Awesome! I'll remember that.")
        else:
            print("Understood. I'll try better next time!")
    else:
        print("Invalid choice. Returning to main menu.")

    # Loop control
    stay = input("\nWant to listen to another song? (yes/no): ").lower()
    if stay == "no":
        print(f"Goodbye {user_name}! You listened to {playlist_count} tracks today.")
        break