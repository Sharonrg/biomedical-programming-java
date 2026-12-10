import math

start_cell_count = 1000
growth_rate = 0.3
time_days = 9

#calculate the amount of cells after 9 days
cell_growth_calulation = (
    start_cell_count * 
    math.exp(growth_rate * time_days)
)

print(f"Number of cells before growth: {start_cell_count}")
print(f"Number of cells after nine days: {cell_growth_calulation:.2f}")