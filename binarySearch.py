import random
list = [random.randint(1, 100) for i in range(10)]

list.sort()
print(list)

key = int(input("Enter the number you are looking for: "))
def binarySearch(list, low, high): 
    if low > high:
        return -1
    mid = (low + high)//2
    print(mid)
    if list[mid] == key:
        print("Value Found")
        return mid
    elif key < list[mid]:
       return binarySearch(list, low, mid - 1)
    else:
       return binarySearch(list, mid + 1, high)

result = binarySearch(list, 0, len(list) - 1)
print(result)

if result != -1:
    print(f"{key} found at index {result}")
else:
    print("The value is not in the list")    