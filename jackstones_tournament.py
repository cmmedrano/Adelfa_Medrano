scores = []
for i in range(5):
    score = int(input(f"Enter Score {i + 1}: "))
    while score < 0 or score > 10:
        score = int(input("Invalid score, it needs to be from 0-10."))
    scores.append(score)

original_scores = scores.copy()
print(f"\nOriginal Scores: {scores} \nBackup successfully created.")

while True:
    choice = int(input("Enter your choice: "))

    if choice == 1:
        print(f"Current Scores: {scores}")

    elif choice == 2:
        new_score = int(input("Enter Score to add: "))
        while new_score < 0 or new_score > 10:
            new_score = int(input("Score must be 0 to 10: "))
        scores.append(new_score)
        print(f"Updated Scores: {scores}")

    elif choice == 3:
        index = int(input("Enter index number: "))
        while index < 0 or index > len(scores):
            print("Invalid index. Try again:")
            index = int(input())
        val = int(input("Enter Score from 0 to 10: "))
        while val < 0 or val > 10:
            val = int(input("Score must be 0 to 10. Try again: "))
        scores.insert(index, val)
        print(f"Updated Scores: {scores}")

    elif choice == 4:
        target = int(input("Enter score to remove: "))
        if target in scores:
            scores.remove(target)
            print(f"Updated Scores: {scores}")
        else:
            print("Score not found.")

    elif choice == 5:
        if len(scores) > 0:
            removed = scores.pop()
            print(f"Removed last score: {removed}")
            print(f"Updated Scores: {scores}")
        else:
            print("No scores to remove.")

    elif choice == 6:
        find = int(input("Enter score to search: "))
        count = scores.count(find)
        if count > 0:
            position = scores.index(find)
            print(f"Number of Occurrences: {count}")
            print(f"First Index: {position}")
        else:
            print("Score not found.")

    elif choice == 7:
        if len(scores) == 0:
            print("No scores available.")
        else:
            total = sum(scores)
            count = len(scores)
            average = total / count
            highest = max(scores)
            lowest = min(scores)
            print("-------- SCORE STATISTICS --------")
            print(f"Scores: {scores}")
            print(f"Number of Scores: {count}")
            print(f"Total Score: {total}")
            print(f"Average Score: {average}")
            print(f"Highest Score: {highest}")
            print(f"Lowest Score: {lowest}")

    elif choice == 8:
        order = input("Enter A for Ascending, D for Descending: ".upper())
        if order == "A":
            scores.sort()
            print(f"Sorted Scores: {scores}")
        elif order == "D":
            scores.sort()
            scores.reverse()
            print(f"Sorted Scores: {scores}")
        else:
            print("Invalid choice.")

    elif choice == 9:
        scores.reverse()
        print(f"Reversed Scores: {scores}")

    elif choice == 10:
        scores.clear()
        print("All scores have been cleared.")

    elif choice == 11:
        scores = original_scores.copy()
        print("Original scores successfully restored.")
        print(f"Current Scores: {scores}")

    elif choice == 12:
        print("Thank you for using the system!")
        break

    else:
        print("Invalid choice. Please enter 1-12.")
