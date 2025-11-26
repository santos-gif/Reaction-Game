def insertion_sort(nums):
    for i in range(len(nums)+1):
        key = nums[i]
        j = i - 1
        while j >= 0 and key > nums[j]:
            nums[j+1] = key
            j -= 1
        nums[j+1] = key
    return 
def bubble_sort(nums):
    for i in range(len(nums)):
        swapper = False
        for j in range(0,len(nums)-i-1):
            if nums[j] > nums[j+1]:
                nums[j],nums[j+1] = nums[j+1],nums[j]
                swapper = True
        if not swapper:
            break

    return nums
def selection_sort(nums):
    n = len(nums)
    for i in range(n):
        min_idx = i
        for j in range(i+1, n):
            if nums[j] < nums[min_idx]:
                min_idx = j
        nums[i],nums[min_idx] = nums[min_idx],nums[i]
    return nums
print(bubble_sort([1,7,5,4,8,5]))
print(selection_sort([2,6,5,8,3,5]))
