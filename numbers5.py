"""
1. Code to input the five numbers.
2. Put the inputs into a list.
3. Add the inputs.
4. Divide by the lengt of the list.
5. Print mean as string type.
"""

first = int(input("Input the first number: "))
second = int(input("Input the second number: "))
third = int(input("Input the third number: "))
fourth = int(input("Input the fourth number: "))
fifth = int(input("Input the fifth number: "))

Ave_List = [first, second, third, fourth, fifth]
# print(Ave_List)
# print(type(Ave_List))

ave = (first + second + third + fourth + fifth)
Ave = ave / len(Ave_List)
Ave = str(Ave)
# print(ave)
print(Ave)
print(type(Ave))