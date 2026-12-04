

# def commonele(list1, list2):
#     result = []
#     for i in list1:
#         if i in list2:
#             result.append(i)
#     return result

# print(commonele([1, 2, 3, 4, 8], [3, 4, 5, 6, 8]))


#------------------------

def countele(list1):
    result = {}
    for i in list1:
        if i in result:
            result[i] += 1
        else:
            result[i] = 1
    return result

print(countele([1,2,2,3,3,3,4,4,4,4]))
