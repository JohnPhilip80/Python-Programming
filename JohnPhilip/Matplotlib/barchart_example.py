import matplotlib.pyplot as plt

categories = ["Maths", "Science", "English","History","Geograpy"]
scores = [88,92,80,75,85]
plt.bar(categories,scores,color="orange")
plt.xlabel("Categories")
plt.ylabel("Scores")
plt.title("Exam Scores by Subjects")
plt.grid()
plt.show()