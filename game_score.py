# game_score.py

# Input Collection: Prompt for player name
name = input("Enter player's name: ")

# Numeric Input Processing: Convert games played to integer
games_played = int(input("Enter number of games played: "))

# Score Data Entry: Convert total score to integer
total_score = int(input("Enter total score achieved: "))

# Computation: Calculate average
average_score = total_score / games_played

# Output Display: Formatted results
print(f"\nPlayer: {name}")
print(f"Games Played: {games_played}")
print(f"Total Score: {total_score}")
print(f"Average Score: {average_score}")
