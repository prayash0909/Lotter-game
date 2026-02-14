import random

players = int(input("Enter the number of players: "))

tickets = []
for i in range(players):
    print(f"\nEnter 10 unique numbers (1–90) for Player {i+1}:")
    player_ticket = []

    while len(player_ticket) < 10:
        num = int(input(f"Enter number {len(player_ticket)+1}: "))

        if num < 1 or num > 90:
            print("Number must be between 1 and 90.")
        elif num in player_ticket:
            print("Number already entered. Choose a unique number.")
        else:
            player_ticket.append(num)

    tickets.append(player_ticket)

print("\nTickets for each player:")
for i in range(players):
    print(f"Player {i+1}: {tickets[i]}")

drawn_numbers = []

while len(drawn_numbers) < 90:
    number = random.randint(1, 90)

    if number not in drawn_numbers:
        drawn_numbers.append(number)
        print(f"\nNumber drawn: {number}")

        for i in range(players):
            if number in tickets[i]:
                print(f"Player {i+1} has the number {number}!")
        winner_check = input(
            "Has someone won? (yes/no): "
        ).lower()

        if winner_check == "yes":
            winner = int(input("Enter winning player number: "))
            print(f"\n🎉 Player {winner} is the winner! Game over.")
            break

        if len(drawn_numbers) == 90:
            print("\nAll numbers drawn. Game over!")
            break
