import math

control_expression = 2.0
treatment_expression = 8.0

expression_fold = treatment_expression / control_expression

percent_change = (expression_fold - 1) * 100

log2_fold_change = math.log2(expression_fold)

print(f"The expression fold: {expression_fold:.2f}")
print(f"The percent change: {percent_change:.2f}%")
print(f"The log2 fold change: {log2_fold_change:.2f}")

#Zelfstandige oefening 7 — Molecular response analysis
#Gene	Control expression	Treatment expression
#RUNX2	    1.5	                6.3
#ALPL	    2.4	                4.8
#SOX9	    3.2	                0.8
#Bereken voor ieder gen de fold change, procentuele verandering en log2 fold change.
#Interpreteer daarna zelfstandig welke genen een hogere of lagere expressie vertonen in de treatmentgroep.
#Gebruik voorlopig afzonderlijke variabelen. In latere lessen leren we hoe je dergelijke herhalende berekeningen efficiënter uitvoert met loops en functions.

c_RUNX2 = 1.5
t_RUNX2 = 6.3

c_ALPL = 2.4
t_ALPL = 4.8

c_SOX9 = 3.2
t_SOX9 = 0.8

#RUNX9
Runx9_fold_change = t_RUNX2 / c_RUNX2
Runx9_proc_change = (Runx9_fold_change - 1) * 100
Runx9_Log2_change = math.log2(Runx9_fold_change)

print(f"RUNX9 fold change: {Runx9_fold_change:.2f}")
print(f'RUNX9 procentual change: {Runx9_proc_change:.2f}')
print(f"RuNX9 log2 change: {Runx9_Log2_change:.2f}")

#ALPL
ALPL_fold_change = t_ALPL / c_ALPL
ALPL_proc_change = (ALPL_fold_change - 1) * 100
ALPL_Log2_change = math.log2(ALPL_fold_change)

print(f"ALPL fold change: {ALPL_fold_change:.2f}")
print(f'ALPL procentual change: {ALPL_proc_change:.2f}')
print(f"ALPL log2 change: {ALPL_Log2_change:.2f}")

#SOX9
Sox9_fold_change = t_SOX9 / c_SOX9
Sox9_proc_change = (Sox9_fold_change - 1) * 100
Sox9_Log2_change = math.log2(Sox9_fold_change)

print(f"SOX9 fold change: {Sox9_fold_change:.2f}")
print(f'SOX9 procentual change: {Sox9_proc_change:.2f}')
print(f"SOX9 log2 change: {Sox9_Log2_change:.2f}")

print("Level of gene expression (high to low): RUNX9, ALPL, SOX9")