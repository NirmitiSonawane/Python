# Write a program to accept marks of 6 students and display them in a sorted manner

marks = []

m1 = input("Enter marks 1:\n ")
marks.append(m1)

m2 = input("Enter marks 2:\n ")
marks.append(m2)

m3 = input("Enter marks 3:\n ")
marks.append(m3)

m4 = input("Enter marks 4:\n ")
marks.append(m4)

m5 = input("Enter marks 5:\n ")
marks.append(m5)

m6 = input("Enter marks 6:\n ")
marks.append(m6)

marks.sort()

print(marks)
