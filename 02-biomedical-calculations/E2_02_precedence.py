initial_cells = 5000
final_cells = 25000

growth_percentage = (final_cells - initial_cells)/initial_cells * 100

print(f"Growth of cells: {growth_percentage:.0f} %")

ex1 = 5 + 2 * 3
print(ex1)
#11
ex2 = 2 ** 3 * 4
print(ex2)
#32
ex3 = 100 / 5 * 2
print(ex3)
#40
ex4 = 100 / (5 * 2)
print(ex4)
#20
ex5 = 0 % 6
print(ex5)
#0
ex6 = 2 ** 3 ** 2
print(ex6)
#64

#2.3 Expressions & Statements
#Python evalueert eerst de rechterkant van het assignment statement. Daarna koppelt Python de naam aan het resulterende object.
#2.4 Type conversion & Numerical Precision
#Operand A	Operand B	Bewerking	Resultaattype
#   int	    int	    +	    int
#   int	    float	+	    float
#   int	    float	*	    float
#   int	    int	    /	    float
#   int	    int	    //	    int
#   float	int	    //	    float

#2.4.2 Explicit type conversion
total_cells = "5000"
number_of_cells = int(total_cells)

print(type(total_cells))
print(type(number_of_cells))

#2.4.3 Truncation versus rounding
amount_of_cells = 7500.657

int_cells = int(amount_of_cells)
round_cells = round(amount_of_cells)

print(int_cells)
print(round_cells)

