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
            print("1. Badtameez Dil")
            print("2. Kala Chashma")
            print("3. Kar Gayi Chull")
            choice = int(input("Choose a song number (1-3): "))
            match choice:
                case 1:
                    selected_song = "Badtameez Dil"
                case 2:
                    selected_song = "Kala Chashma"
                case 3:
                    selected_song = "Kar Gayi Chull"
                case _:
                    selected_song = ""

        case "sad":
            print("1. Agar Tum Saath Ho")
            print("2. Channa Mereya")
            print("3. Kabira")
            choice = int(input("Choose a song number (1-3): "))
            match choice:
                case 1:
                    selected_song = "Agar Tum Saath Ho"
                case 2:
                    selected_song = "Channa Mereya"
                case 3:
                    selected_song = "Kabira"
                case _:
                    selected_song = ""
          

        case "chill":
            print("1. Shaam")
            print("2. Ilahi")
            print("3. Kho Gaye Hum Kahan")
            choice = int(input("Choose a song number (1-3): "))
            match choice:
                case 1:
                    selected_song = "Shaam"
                case 2:
                    selected_song = "Ilahi"
                case 3:
                    selected_song = "Kho Gaye Hum Kahan"
                case _:
                    selected_song = ""         

        case "romantic":
            print("1. Kesariya")
            print("2. Raataan Lambiyan")
            print("3. Tum Se Hi")
            choice = int(input("Choose a song number (1-3): "))
            match choice:
                case 1:
                    selected_song = "Kesariya"
                case 2:
                    selected_song = "Raataan Lambiyan"
                case 3:
                    selected_song = "Tum Se Hi"
                case _:
                    selected_song = ""



        case "motivational":
            print("1. Lakshya")
            print("2. Chak De India")
            print("3. Zinda")
            choice = int(input("Choose a song number (1-3): "))
            match choice:
                case 1:
                    selected_song = "Lakshya"
                case 2:
                    selected_song = "Chak De India"
                case 3:
                    selected_song = "Zinda"
                case _:
                    selected_song = ""


        case "angry":
            print("1. Aarambh Hai Prachand")
            print("2. Sultan Title Track")
            print("3. Zinda (Bhaag Milkha Bhaag)")
            match choice:
                case 1:
                    selected_song = "Aarambh Hai Prachand"
                case 2:
                    selected_song = "Sultan Title Track"
                case 3:
                    selected_song = "Zinda (Bhaag Milkha Bhaag)"
                case _:
                    selected_song = ""


        case _:
            print("Unknown mood! Try 'happy' or 'chill'.")
            continue


    if selected_song != "":
        print(f"\n Now playing: {selected_song}...")

        recently_played = selected_song
        playlist_count += 1

        feedback = input("Did you like this recommendation? (y/n): ").lower()

        if feedback == 'y':
            print("Awesome! I'll remember that.")
        else:
            print("Understood. I'll try better next time!")

    else:
        print("Invalid choice. Returning to main menu.")

    stay = input("\nWant to listen to another song? (yes/no): ").lower()

    if stay == "no":
        print(f"Goodbye {user_name}! You listened to {playlist_count} tracks today.")
        break