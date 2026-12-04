# Find elements present in List1 but not in List2

list1 = [1, 2, 3, 4, 8]
list2 = [3, 4, 5, 6, 8]

def findele(list1,list2):
    result = []
    for i in list1:
        if i not in list2:
            result.append(i)
    return result



print(findele(list1,list2))