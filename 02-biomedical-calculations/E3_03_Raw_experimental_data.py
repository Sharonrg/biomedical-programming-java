#Zelfstandige oefening 3 — Raw experimental data
#Een laboratorium levert de volgende gegevens aan:
raw_initial_cells = "15000"
raw_growth_factor = "1.65"
raw_viability = "93.75"

#Converteer de gegevens naar geschikte numerieke datatypes. 
#Bereken het verwachte aantal cellen na groei, geef het datatype van het resultaat weer en presenteer het zowel als afgerond geheel getal als met twee decimalen.
#Controleer daarna of de oorspronkelijke ruwe variabelen nog strings zijn.

num_raw_initial_cells = int(raw_initial_cells)
num_raw_growth_factor = float(raw_growth_factor)
num_raw_viability = float(raw_viability)

num_cells_after_growth = num_raw_initial_cells * num_raw_growth_factor

print(f"Number of cells after growth: {num_cells_after_growth:.0f} cells")
print(f"Number of cells after growth: {num_cells_after_growth} cells")
print(type(num_cells_after_growth))

print(type(raw_initial_cells))
print(type(raw_growth_factor))
print(type(raw_viability))