from collections import Counter

i = "tmp.txt"
i = "in/1.txt"


c = Counter(int(ll) for ll in open(i))
least = most = 1

for x, _ in c.most_common(3):
    most *= x


for x, _ in c.most_common()[:-4:-1]:
    least *= x

print(most, least)
