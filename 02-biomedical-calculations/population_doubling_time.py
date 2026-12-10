import math

inital_cells = 1000
first_tp_cells = 4000
time_hours = 72

#calculate specific growth rate r= (ln(Nt/N0) / t). In python gebruik je log voor ln
growth_rate = (
    math.log(first_tp_cells/inital_cells)
    /time_hours
)

#calculate population doubling time t=ln2/r
population_doubling_time= (
    math.log(2)
    /growth_rate
)

print(f"The growth rate of the cells is: {growth_rate:.4f}")
print(f"The doubling time of the cell population is: {population_doubling_time:.2f}")

#Zelfstandige oefening 8 — Growth kinetics
#Parameter	    BMAC	RIA	    BoneFlo
#Initial cells	10.000	10.000	10.000
#Final cells	45.000	32.000	28.000
#Incubation time (hours)	96	96	96

#Bereken voor iedere populatie de specifieke groeisnelheid, population doubling time, fold change en procentuele groei.

#Voorspel daarna hoeveel cellen er na 120 uur zouden zijn als de geschatte groeisnelheid constant blijft.

#Interpreteer welke populatie het snelst groeit en welke aannames aan je conclusie ten grondslag liggen.

bmac_in = 10000
bmac_fi = 45000
bmac_time = 96
ria_in = 10000
ria_fi = 32000
ria_time = 96
boneflo_in = 10000
boneflo_fi = 28000
boneflo_time = 96
#bmac
bmac_growth_rate = (
    math.log(bmac_fi/bmac_in)
    / bmac_time
)
bmac_population_doubling = math.log(2) / bmac_growth_rate

bmac_fold_change = bmac_fi / bmac_in

Bmac_proc = (
    (bmac_fold_change - 1)
    *100
)
print(f"bmac growth rate: {bmac_growth_rate:.4f}")
print(f"bmac population doubling time: {bmac_population_doubling:.2f}")
print(f"bmac fold change: {bmac_fold_change:.2f}")
print(f"bmac procentual growth: {Bmac_proc:.2f}")

#na 120 uur, N(t) = N0 e^rt
cells_120_hr = (bmac_in * 
(math.e**(bmac_growth_rate * 120))
)
print(f"Number of cells after 120 hours: {cells_120_hr:.0f}")

#ria
ria_growth_rate = (
    math.log(ria_fi/ria_in)
    / ria_time
)
ria_population_doubling = math.log(2) / ria_growth_rate

ria_fold_change = ria_fi / ria_in

ria_proc = (
    (ria_fold_change - 1)
    *100
)
print(f"ria growth rate: {ria_growth_rate:.4f}")
print(f"ria population doubling time: {ria_population_doubling:.2f}")
print(f"ria fold change: {ria_fold_change:.2f}")
print(f"ria procentual growth: {ria_proc:.2f}")

#na 120 uur, N(t) = N0 e^rt
cells_120_hr = (ria_in * 
(math.e**(ria_growth_rate * 120))
)
print(f"Number of cells after 120 hours: {cells_120_hr:.0f}")