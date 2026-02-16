import random

def choose_difficulty():
    print("\n🪖 ===== MISSION BRIEFING ===== 🪖")
    print("Rank Mode\t\tRange\t\tAttempts")
    print("------------------------------------------------")
    print("1. 🎖️ Cadet Mode\t1 – 50\t\tUnlimited")
    print("2. 🪖 Commando Mode\t1 – 100\t\t10 attempts")
    print("3. 🔫 Special Forces\t1 – 200\t\t7 attempts")
    print("4. 💣 War Zone Mode\t1 – 500\t\t5 attempts")
    print("------------------------------------------------")

    choice = int(input("Select your Mission Level (1-4): "))

    if choice == 1:
        print("\n🎖️ You selected Cadet Mode (Unlimited Attempts)")
        return 50, None
    elif choice == 2:
        print("\n🪖 You selected Commando Mode (10 Attempts)")
        return 100, 10
    elif choice == 3:
        print("\n🔫 You selected Special Forces Mode (7 Attempts)")
        return 200, 7
    elif choice == 4:
        print("\n💣 You selected War Zone Mode (5 Attempts)")
        return 500, 5
    else:
        print("\nInvalid choice! Defaulting to Cadet Mode.")
        return 50, None


def play_game():
    print("\n🪖 Welcome to OPERATION NUMBER STRIKE 🪖")

    num_players = int(input("Enter number of soldiers: "))
    players = {}

    for i in range(num_players):
        name = input(f"Enter Soldier {i+1} name: ")
        players[name] = 0

    max_range, max_attempts = choose_difficulty()

    secret_number = random.randint(1, max_range)
    print(f"\n🎯 Mission: Guess the secret code between 1 and {max_range}")

    winner = None

    while True:
        for name in players:

            # Skip player if attempts exhausted
            if max_attempts and players[name] >= max_attempts:
                continue

            guess = int(input(f"{name}, enter your code guess: "))
            players[name] += 1

            if guess < secret_number:
                print("📡 Target is Higher!")
            elif guess > secret_number:
                print("📡 Target is Lower!")
            else:
                print(f"\n🏆 Mission Accomplished! {name} cracked the code!")
                winner = name
                break

            # Show remaining attempts (if limited mode)
            if max_attempts:
                remaining = max_attempts - players[name]
                print(f"⏳ Remaining attempts for {name}: {remaining}")

        if winner:
            break

        # If all players used their attempts
        if max_attempts:
            if all(players[name] >= max_attempts for name in players):
                print("\n💥 Mission Failed! No one cracked the code.")
                print(f"The secret code was {secret_number}")
                break

    return players


def show_leaderboard(players):
    print("\n🏅 ===== BATTLE RANKINGS ===== 🏅")

    sorted_players = sorted(players.items(), key=lambda x: x[1])

    for rank, (name, attempts) in enumerate(sorted_players, start=1):
        if rank == 1:
            medal = "🥇"
        elif rank == 2:
            medal = "🥈"
        elif rank == 3:
            medal = "🥉"
        else:
            medal = "🎖️"

        print(f"{medal} {rank}. {name} - {attempts} attempts")


while True:
    players = play_game()
    show_leaderboard(players)

    again = input("\nDeploy again? (yes/no): ").lower()
    if again != "yes":
        print("🪖 Operation Terminated. Good job soldiers!")
        break
