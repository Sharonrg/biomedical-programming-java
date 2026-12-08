#Je bent een onderzoeker die de osteogene differentiatie van humane mesenchymale stromale cellen (hBM-MSCs) onderzoekt.

#Je hebt een sample op dag 14 geanalyseerd. De resultaten moeten worden verwerkt in een eenvoudig Python-programma.

Experiment_ID_OST = "2026-001"
Cell_type_hBM = "MSC"
Cell_source = "BMAC"
Differentiation_day	= 14
Initial_cell_count = 10000
Current_cell_count = 24500
Cell_viability_pr = 94.678
#In report with one f
ALP_activity_UL = 2.4567
#In report with two f
Relative_RUNX2_expression = 3.782
#In report with two f
Mineralization_detected = True
Contamination_detected = False

print("OSTEOGENIC DIFFERENTIATION PROFILE")
print("Experiment information")
print(f"Experiment ID: {Experiment_ID_OST}")
print(f"Type of cell: {Cell_type_hBM}")
print(f"Cell source: {Cell_source}")

print("Cell culture parameters")
print(f"Differentiation on day: {Differentiation_day}")
print(type(Differentiation_day))
print(f"Number of cells: {Initial_cell_count}")
print(f"current cell amount: {Current_cell_count}")
print(f"Cell viability: {Cell_viability_pr:.1f}")
print(type(Cell_viability_pr))

print("Osteogenic differentiation")
print(f"ALP activity: {ALP_activity_UL:.2f} U per L")
print(f"RUNX2 expression: {Relative_RUNX2_expression:.2f}")
print(f"Mineralization detected: {Mineralization_detected}")
print(type(Mineralization_detected))

print("Quality control")
print(f"contanimation detected: {Contamination_detected}")

Initial_cell_count = 10000
Current_cell_count = Initial_cell_count
Initial_cell_count = 20000

print(Initial_cell_count)
print(Current_cell_count)