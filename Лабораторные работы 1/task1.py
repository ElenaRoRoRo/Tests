numbers = [2, -93, -2, 8, None, -44, -1, -85, -14, 90, -22, -90, -100, -8, 38, -92, -45, 67, 53, 25]

# TODO заменить значение пропущенного элемента средним арифметическим
len_numbers = len(numbers)
none_index = numbers.index(None)
new_numbers = numbers[:none_index] + numbers[none_index+1:]
sum_numbers = sum(new_numbers)
average_numbers = sum_numbers / len_numbers
numbers[none_index] = average_numbers
print("Измененный список:", numbers)
