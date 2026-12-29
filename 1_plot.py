import matplotlib.pyplot as plt 
# match_no = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
match_no = list(range(1,11)) #create list
print(match_no)
batter_scores = [24, 58, 12, 87, 45, 96, 33, 71, 18, 64]

plt.plot(match_no,batter_scores,marker='o')
plt.title('Batter performance in world cup')
plt.xlabel("Match No")
plt.ylabel("Score")
plt.show()