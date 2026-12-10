#Zelfstandige oefening 6 — Laboratory dilution
#Je hebt een stockoplossing met een concentratie van 250 µg/mL. Je wilt 15 mL bereiden met een concentratie van 35 µg/mL.
#Maak een programma dat het benodigde stockvolume, het volume verdunningsmiddel en de verdunningsfactor berekent.
#Bonus: bereken de totale massa opgeloste stof in de eindoplossing. Vermeld bij ieder resultaat de juiste meeteenheid

stock_dilution = 250
target_volume = 15
target_dilution = 35

# cV=cV 250V=15*35

#stock volume
stock_volume = (
    (target_volume * target_dilution)
    / stock_dilution
)

print(f"The needed stock volume: {stock_volume} mL")

#volume of dilutant 
dilutant_volume = target_volume - stock_volume

print(f"The volume of the dilutant: {dilutant_volume} mL")

#dilutant factor
dilutant_factor = stock_dilution / target_dilution

print(f"The dilutant factor: {dilutant_factor:.1f}")

#the mass in the final dilution (C=m/V --> m=CV)
mass_final_dilution = target_volume * target_dilution

print(f"The mass of the final dilution: {mass_final_dilution} µg")



