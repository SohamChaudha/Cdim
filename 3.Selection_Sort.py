def selection_sort(arr):
    n = len(arr)
    for i in range(0 , n-1):
        min_index = i
        for j in range(i + 1 , n):
            if(arr[min_index] > arr[j]):
                min_index = j

        arr[i],arr[min_index] = arr[min_index],arr[i]
        print(f"Pass {i + 1} = {arr}")

n = int(input("Enter number of elements: "))

arr = []

print("Enter elements:")
for i in range(n):
    element = int(input())
    arr.append(element)

# Call Selection Sort
selection_sort(arr)

# Print sorted array
print("\nSorted Array:")
print(arr)
