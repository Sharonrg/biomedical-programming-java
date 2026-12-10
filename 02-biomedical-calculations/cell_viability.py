#Zelfstandige oefening 5 — Cell viability comparison
#Parameter	Control	Treatment
#Live cells	18.500	21.300
#Dead cells	1.500	700

#Bereken zelfstandig de totale celpopulatie per groep, de viability, de mortality, 
# het verschil in viability in procentpunten en de relatieve verandering in viability ten opzichte van de controlegroep.
#Presenteer de resultaten in een overzichtelijke terminalrapportage.

live_cells_co = 18500
live_cells_tr = 21300
dead_cells_co = 1500
dead_cells_tr = 700

pop_co_cells = live_cells_co + dead_cells_co
pop_tr_cells = live_cells_tr + dead_cells_tr

viability_co_cells = (live_cells_co / dead_cells_co) *100
viability_tr_cells = (live_cells_tr / dead_cells_tr) *100

mortality_co_cells = (dead_cells_co / live_cells_co) *100
mortality_tr_cells = (dead_cells_tr / live_cells_tr) *100


change_groups = (live_cells_tr / dead_cells_tr) - (live_cells_co / dead_cells_co)
change_groups_percentage = ((live_cells_tr / dead_cells_tr) - (live_cells_co / dead_cells_co)) * 100

print(f"Control group: {pop_co_cells}")
print(f"Treatment group: {pop_tr_cells}")

print(f"Viability control group: {viability_co_cells:.0f}")
print(f"Viability treatment group: {viability_tr_cells:.0f}")
print(f"Mortality control group: {mortality_co_cells:.0f}")
print(f"Mortality treatment group: {mortality_tr_cells:.0f}")

print(f"Difference in viability: {change_groups:.2f}")
print(f"Difference in viability in percentage: {change_groups_percentage:.2f}%")

