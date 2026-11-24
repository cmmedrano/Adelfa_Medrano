# Chrizzia Jillian M. Medrano
# 8-Adelfa
# 11-24-2026
# Activity 1 – Student Quiz Score Analyzer

score = []
for i in range(5):
    score.append(int(input(f"Enter score for Quiz {i+1}: ")))
print(f"Quiz Scores: {score}")
print(f"Number of Scores: {len(score)}")
print(f"Total Score: {sum(score)}")
print(f"Average Score: {sum(score)/len(score):.2f}")
print(f"Highest Score: {max(score)}")
print(f"Lowest Score: {min(score)}")
print(f"Ascending Score: {sorted(score)}")
score.reverse()
print(f"Descending Score: {score}")
print(f"Original Scores: {score}")
