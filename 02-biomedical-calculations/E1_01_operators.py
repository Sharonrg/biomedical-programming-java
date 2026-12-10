#Zelfstandige oefening 1 — Cell culture distribution
#Je beschikt over 87.500 cellen en wilt per well 6.000 cellen uitzaaien.
#1. Bereken het aantal volledige wells, het aantal resterende cellen en het totale aantal uitgezaaide cellen. 
#2. Bereken vervolgens hoeveel cellen er theoretisch in één well zitten na vier volledige verdubbelingen.
#3. Gebruik variabelen, de juiste operatoren en f-strings. Vermeld ook de datatypes van je berekende resultaten.

Total_cells = 87500
Cells_per_well = 6000
number_of_doublings = 4

Total_number_wells = Total_cells // Cells_per_well
Rest_number_cells = Total_cells % Cells_per_well

Used_cells = Total_cells - Rest_number_cells

print(f"Number of used wells: {Total_number_wells} wells")
print(f"Amount of cells that are not used: {Rest_number_cells} cells")
print(f"Amount of cells that are used: {Used_cells} cells")
print(type(Total_number_wells), type(Rest_number_cells), type(Used_cells))

Total_cells_Hour = Cells_per_well * 2 ** number_of_doublings

print(f"Number of cells per well after one hour: {Total_cells_Hour} cells")
print(type(Total_cells_Hour))
