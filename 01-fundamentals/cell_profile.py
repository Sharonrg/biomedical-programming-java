#F-strings — Variabelen weergeven. Formatted string literals, ook wel f-strings genoemd.
#De f vóór de aanhalingstekens vertelt Python dat het expressies tussen accolades moet evalueren en in de tekst moet verwerken.

cell_type = "Osteoblast"
cell_count = 10000
cell_viability = 95.5

print(f"Cell type: {cell_type}")
print(f"Number of cells: {cell_count}")
print(f"Cell viability: {cell_viability}")

#Decimalen formatteren, bv :.2f

gene_expression = 3.756891

print(f'Gene expression: {gene_expression:.2f}')

#Oefening 4

sample_ID= "MSC-001"
gene = "RUNX2"
number_of_cells = 2500
relative_gene_expression = 3.75
incubation_tme_HR = 28

print(f"Sample ID: {sample_ID}")
print(f"Gene type: {gene}")
print(f"Number of cells: {number_of_cells}")
print(f"Gene expression: {relative_gene_expression:.1f}")
print(f"Incubation time: {incubation_tme_HR} Hours")