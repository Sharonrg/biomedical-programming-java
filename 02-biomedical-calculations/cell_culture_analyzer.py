import math
#Onderzoeksscenario
#Je bent een onderzoeker die het groeipotentieel van humane mesenchymale stromale cellen onderzoekt.
#Je hebt twee experimentele groepen: een controlegroep en een treatmentgroep. De gegevens zijn vanuit het laboratorium geëxporteerd als tekst.

#Dataset
#Parameter	            Control	    Treatment
#Experiment ID	        MSC-C001	MSC-T001
#Initial cell count	    "10000"	"10000"
#Live cells	            "28500"	"47500"
#Dead cells	            "1500"	"2500"
#Incubation time (hours)	"72"	"72"
#Relative RUNX expression	"1.25"	"4.75"
#ALP activity (U/L)	        "2.15"	"5.82"

#Deel A — Data preprocessing
#Sla de oorspronkelijke gegevens op als strings. Maak vervolgens afzonderlijke numerieke variabelen door middel van type conversion.
#Behoud de oorspronkelijke gegevens. Controleer met type() of de datatypes correct zijn.

#control
co_ID = "MSC-C001"
co_in_cell = "10000"
co_live_cells = "28500"
co_dead_cells = "1500"
co_incubation_hours = "72"
co_RUNX2_EXP = "1.25"
co_ALP_act_UL = "2.15"

#Treatment
tr_ID = "MSC-T001"
tr_in_cell = "10000"
tr_live_cells = "47500"
tr_dead_cells = "2500"
tr_incubation_hours = "72"
tr_RUNX2_EXP = "4.75"
tr_ALP_act_UL = "5.82"

#Door "map()" te gebruiken kan je meerdere variables tegelijk conventeren
print("Control")
co_in_cell_int, co_live_cells_int, co_dead_cells_int, co_incubation_hours_int = (
    map(int,
    (co_in_cell, co_live_cells, co_dead_cells, co_incubation_hours))
)

co_RUNX2_EXP_flo, co_ALP_act_UL_flo = (
    map(float,
    (co_RUNX2_EXP, co_ALP_act_UL))
)

#door "for value in(): print()" kan je meerdere variables te gelijk oproepen
for value in (co_in_cell_int, co_live_cells_int, co_dead_cells_int, co_incubation_hours_int):
    print(value, type(value))

for value in (co_RUNX2_EXP_flo, co_ALP_act_UL_flo):
    print(value, type(value))

#treatment
print("Treatment")
tr_in_cell_int, tr_live_cells_int, tr_dead_cells_int, tr_incubation_hours_int = (
    map(int,
    (tr_in_cell, tr_live_cells, tr_dead_cells, tr_incubation_hours))
)

tr_RUNX2_EXP_flo, tr_ALP_act_UL_flo = (
    map(float,
    (tr_RUNX2_EXP, tr_ALP_act_UL))
)

#door "for value in(): print()" kan je meerdere variables te gelijk oproepen
for value in (tr_in_cell_int, tr_live_cells_int, tr_dead_cells_int, tr_incubation_hours_int):
    print(value, type(value))

for value in (tr_RUNX2_EXP_flo, tr_ALP_act_UL_flo):
    print(value, type(value))

#Deel B — Biological calculations
#Bereken voor beide groepen:
#Berekening	                Eenheid
#Total cell count	        Cells
#Cell viability             %
#Cell mortality	            %
#Population growth	        %
#Growth fold change	        Dimensionless
#Specific growth rate	    h⁻¹
#Population doubling time   Hours

#control
co_total_cell_count = co_live_cells_int + co_dead_cells_int
co_cell_viability = (co_live_cells_int / co_total_cell_count) *100
co_cell_mortality = (co_dead_cells_int / co_total_cell_count) *100

co_population_growth = (
    (co_total_cell_count - co_in_cell_int) 
    / co_in_cell_int) *100

co_fold_change = co_total_cell_count / co_in_cell_int

co_growth_rate = (
    (math.log(co_total_cell_count/co_in_cell_int))
    /co_incubation_hours_int

)

co_pop_doubling_time = math.log(2) / co_growth_rate

print("Control group")
print(f"Total cell count: {co_total_cell_count:.0f}")
print(f"Cell viability: {co_cell_viability:.2f}%")
print(f"Cell mortality: {co_cell_mortality:.2f}%")
print(f"Population growth: {co_population_growth:.2f}%")
print(f"Growth fold change: {co_fold_change:.4f}")
print(f"Growth rate: {co_growth_rate:.4f}h^-1")
print(f"Population doubling time: {co_pop_doubling_time:.2f}Hours")

#treatment
tr_total_cell_count = tr_live_cells_int + tr_dead_cells_int
tr_cell_viability = (tr_live_cells_int / tr_total_cell_count) *100
tr_cell_mortality = (tr_dead_cells_int / tr_total_cell_count) *100

tr_population_growth = (
    (tr_total_cell_count - tr_in_cell_int) 
    / tr_in_cell_int) *100

tr_fold_change = tr_total_cell_count / tr_in_cell_int

tr_growth_rate = (
    (math.log(tr_total_cell_count/tr_in_cell_int))
    /tr_incubation_hours_int

)

tr_pop_doubling_time = math.log(2) / tr_growth_rate

print("Treatment group")
print(f"Total cell count: {tr_total_cell_count:.0f}")
print(f"Cell viability: {tr_cell_viability:.2f}%")
print(f"Cell mortality: {tr_cell_mortality:.2f}%")
print(f"Population growth: {tr_population_growth:.2f}%")
print(f"Growth fold change: {tr_fold_change:.4f}")
print(f"Growth rate: {tr_growth_rate:.4f}h^-1")
print(f"Population doubling time: {tr_pop_doubling_time:.2f}Hours")

#RUNX
runx_fold_change = tr_RUNX2_EXP_flo / co_RUNX2_EXP_flo
runx_per_change = (runx_fold_change - 1) *100
runx_log2_change = (math.log2(runx_fold_change))

print("RUNX2")
print(f"RUNX fold change: {runx_fold_change:.2f}")
print(f"RUNX per change: {runx_per_change:.2f}")
print(f"RUNX LOG2 chnage: {runx_log2_change:.2f}")

#ALP
ALP_fold_change = tr_ALP_act_UL_flo / co_ALP_act_UL_flo
ALP_per_change = (ALP_fold_change - 1) *100
ALP_log2_change = (math.log2(ALP_fold_change))

print("ALP")
print(f"ALP fold change: {ALP_fold_change:.2f}")
print(f"ALP per change: {ALP_per_change:.2f}")
print(f"ALP LOG2 chnage: {ALP_log2_change:.2f}")

#Deel C — Mathematical prediction
#Gebruik het exponentiële groeimodel om voor beide groepen het totale aantal cellen na 120 uur te voorspellen.

#Gebruik de groeisnelheid die je in deel B hebt berekend.

timepoint_two = 120
co_cells_120_hr = (co_in_cell_int * math.e**(co_growth_rate * timepoint_two))
print(f"Control growht after 120 hours: {co_cells_120_hr:.2f}")

tr_cells_120_hr = (tr_in_cell_int * math.e**(tr_growth_rate * timepoint_two))
print(f"Treatment growht after 120 hours: {tr_cells_120_hr:.2f}")
