nums = [1,2,3,4,1,3,2,5,3]

duplicate = set()


for i in nums:
    j = 1
    if i in duplicate:
        j += 1

    else:
        duplicate.add(i)
    print(f"{i} appears {j} times")
        
    