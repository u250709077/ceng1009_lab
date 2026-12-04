# list1=[1,2,3,4]
# list2=["Red", "Green", "Black"]
# list1.extend(list2)
# print(list1)
# def combined(list1,list2):
#     combined=list1+list2
#     print(combined)
#
# list1=[1,2,3,4]
# list2=["Red", "Green", "Black"]
# combined(list1,list2)

# list1 = [1, 2, 3, 4, 5]
# list2 = [3, 4, 5, 6, 7]
#
#
# def checklists(list1,list2):
#     for elem in list1:
#         if elem in list2:
#             print(elem)
#
# checklists(list1,list2)


# def palindrome(list):
#     reversed_list =[]
#     for elem in list:
#         reversed_list.insert(0,elem)
#     if list == reversed_list:
#         print("Palindrome")
#     else:
#         print("Not Palindrome")
# a=[1,2,3,2,1]
# b=[4,5,6]
# palindrome(a)
# palindrome(b)
# def second_largest(arr):
#     largest =max(arr)
#     second=None
#     for elem in arr:
#         if elem != largest:
#            if second == None or elem > second:
#                second = elem
#     return second
# a=[18,3,8,16,23,0]
# print(second_largest(a))


# def filter_range(list):
#     newlist=[]
#     for item in list:
#         if item >= 10 and item <50:
#             newlist.append(item)
#     return newlist
# a=[2,5,4,9,45,68,97,132,50,12,36,29,47]
# print(filter_range(a))


# def interleavestring(string1,string2):
#     result= ""
#     for i in range(len(string1)):
#         result+=string1[i]+string2[i]
#     return result
# print(interleavestring("Cat","Dog"))
# def factorial(n):
#     result =1
#     for i in range(1,n+1):
#         result *= i
#     return result
# print(factorial(5))
# def isStrong(n):
#     total = 0
#     for digit in str(n):
#         total=total+factorial(int(digit))
#     return total == n
# print(isStrong(145))
# passed=0
# failed=0
# total=0
# count=0
#
# score=int(input("enter the score:"))
# while score != -1:
#     if score >= 60:
#         passed+=1
#     else:
#         failed+=1
#     total=total+score
#     count=count+1
#     score=int(input("enter the score:"))
# print("Passed:",passed)
# print("Failed:",failed)
# if count == 0:
#     print("No scores entered")
# else:
#     print("average",total/count)
# def modify(x, numbers):
#     x += 5
#     numbers[0] = x
#     numbers.append(x * 2)
#     return x
# a = 3
# list1 = [1, 2, 3]
# list2 = list1
# list3 = list1[:]
# b = modify(a, list1)
# list2[1] = a + b
# list3.append(b)
# print(a, b)
# print(list1)
# print(list2)
# print(list3)
