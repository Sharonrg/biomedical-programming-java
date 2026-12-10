#Arithmetic operators

#Operator	Naam	Voorbeeld	Resultaat
#   +	Addition	    10 + 3	    13
#   -	Subtraction	    10 - 3	    7
#   *	Multiplication	10 * 3	    30
#   /	Division	    10 / 3	    3.333…
#   //	Floor division	10 // 3	    3 (wat gevuld kan worden)
#   %	Modulo	        10 % 3	    1 (wat er over is 3 rest 1)
#   **	Exponentiation  10 ** 3	    1000

population_a = 10000
population_b = 20000

Community = population_a + population_b

print(Community)

other_community = Community * 3

print(other_community)

#de operator / retourneert bij gewone Python-integers altijd een float, zelfs als de uitkomst wiskundig een geheel getal is.

Community_types = 4
average_c = Community / Community_types

print(average_c)
print(type(average_c))

#wanneer je de rest wilt hebben, gebruik je %
total_cells = 26000
cells_per_well = 5000

full_wells = total_cells // cells_per_well
Remaining_cells = total_cells % cells_per_well

print(f"Total of full wells: {full_wells}")
print(f"Cells that are remaining: {Remaining_cells}")

cell_beginning = 1000
Number_of_doubeling_H = 3

Doubling_after_H = cell_beginning * 2 ** Number_of_doubeling_H

print(f"Number of cells after one hour: {Doubling_after_H}")