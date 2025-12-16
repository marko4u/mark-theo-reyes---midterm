import math
from collections import Counter

#Task 2.1
point1 = (2, 3)
point2 = (6, 7)
point3 = (4, 1)

points = (point1, point2, point3)

def distance(p1, p2):
    return math.sqrt((p2[0] - p1[0])**2 + (p2[1] - p1[1])**2)

def midpoint(p1, p2):
    return ((p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2)

print("Distance:", distance(point1, point2))
print("Midpoint:", midpoint(point1, point2))

try:
    point1[0] = 10
except TypeError as e:
    print("Tuple Error:", e)


#Task 2.2

text = "sir ben please pass me. give me flat uno if possible. please sir(begging)"

words = text.lower().replace(".", "").split()
unique_words = set(words)
word_counts = Counter(words)

print("\nTotal Words:", len(words))
print("Unique Words:", len(unique_words))
print("Most Common Words:", word_counts.most_common())
