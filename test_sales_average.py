from sales_average import calculate_average, calculate_max_sales

assert calculate_average([100, 200, 300, 400, 500]) == 300
assert calculate_average([]) == 0
assert calculate_average([500]) == 500
assert calculate_average([10, 20, 40]) == 23.33

assert calculate_max_sales([100, 200, 500]) == 500
assert calculate_max_sales([300, 150, 200]) == 300
assert calculate_max_sales([]) == 0

print("All tests passed!")