# Find elements present in List1 but not in List2

list1 = [1, 2, 3, 4, 8]
list2 = [3, 4, 5, 6, 8]

# def findele(list1,list2):
#     result = []
#     for i in list1:
#         if i not in list2:
#             result.append(i)
#     return result

# print(findele(list1,list2))


#Find elements that are present in either list but not in both.

# def notcommonele(list1,list2):
#     result = set(list1).union(set(list2))
#     print(result)


# notcommonele(list1,list2)
    


# find only duplicate values with count

list1 = [6,6,77,77,1,2,3,3,4,5,5,6,6,6]

def findduplicatecount(list1):
    result = {}
    for i in list1:
        if i in result:
            result[i] += 1
        else:
            result[i] = 1

    resultcount = {}

    for key in result:
        if result[key] > 1:
            resultcount[key] = result[key]

    return resultcount

print(findduplicatecount(list1))