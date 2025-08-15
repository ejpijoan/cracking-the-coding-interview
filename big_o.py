#Big O

#example: O(N)
def foo(nums):
    sum = 0
    product = 1
    for n in nums:
        sum += n
    for n in nums:
        product *= n
        
    return f"{sum} , {product}"

#example: O(N^2)
def print_pairs(nums):
    pairs = []
    for i in nums:
        for j in nums:
            pairs.append([i, j])
    return pairs
            
