def 二分查找(nums, target):
    left = 0
    right = len(nums) - 1
    while left <= right:
        mid = (left + right) // 2
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


def 冒泡排序(nums):
    n = len(nums)
    for i in range(n):
        for j in range(n - 1 - i):
            if nums[j] > nums[j + 1]:
                nums[j], nums[j + 1] = nums[j + 1], nums[j]
    return nums


def 选择排序(nums):
    n = len(nums)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if nums[j] < nums[min_idx]:
                min_idx = j
        nums[i], nums[min_idx] = nums[min_idx], nums[i]
    return nums


def 插入排序(nums):
    for i in range(1, len(nums)):
        current = nums[i]
        j = i - 1
        while j >= 0 and nums[j] > current:
            nums[j + 1] = nums[j]
            j -= 1
        nums[j + 1] = current
    return nums


def 线性查找(nums, target):
    for i in range(len(nums)):
        if nums[i] == target:
            return i
    return -1


def 求最大值(nums):
    max_val = nums[0]
    for x in nums:
        if x > max_val:
            max_val = x
    return max_val


def 求最小值(nums):
    min_val = nums[0]
    for x in nums:
        if x < min_val:
            min_val = x
    return min_val


def 求和(nums):
    total = 0
    for x in nums:
        total += x
    return total


def 反转数组(nums):
    left = 0
    right = len(nums) - 1
    while left < right:
        nums[left], nums[right] = nums[right], nums[left]
        left += 1
        right -= 1
    return nums


def 最大公约数(a, b):
    while b != 0:
        a, b = b, a % b
    return a


def 最小公倍数(a, b):
    return a * b // 最大公约数(a, b)


def 斐波那契(n):
    if n <= 1:
        return n
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def 阶乘(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


def 判断素数(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


def 快速排序(nums):
    if len(nums) <= 1:
        return nums
    pivot = nums[len(nums) // 2]
    left = [x for x in nums if x < pivot]
    middle = [x for x in nums if x == pivot]
    right = [x for x in nums if x > pivot]
    return 快速排序(left) + middle + 快速排序(right)
