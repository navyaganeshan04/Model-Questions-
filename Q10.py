numbers = [10, 3, 5, 7, 2, 8, 6]
small = large = numbers[0]
for num in numbers:
    if num < small:
        small = num
    if num > large:
        large = num
second_large = small  
for num in numbers:
    if large > num > second_large:
        second_large = num
print("Second largest :", second_large)
