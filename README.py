# A.-Vasya-the-Hipster
a, b = map(int, input().split())
count = 0
lst =[]
while a > 0 and b > 0:
	a -= 1
	b -= 1
	count += 1
lst.append(count)
if a > 0:
	lst.append(a // 2)
if b > 0:
	lst.append(b // 2)
if a == 0 and b == 0:
	lst.append(0)
print(*lst)
