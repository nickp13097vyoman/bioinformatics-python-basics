#  lab stock solution dilution calculator (c1 * v1 = c2 * v2) 

print("--- lab dilution calculator (C1V1 = C2V2) ---") 

c1 = float(input("enter initial stock concentration (C1 in mM or M): "))
c2 = float(input("enter desired final concentration (C2 in same unit): "))
v2 = float(input("enter desired final volume (V2 IN mL): "))

if c1 <= 0 or c2 > c1:
  print("error: initial consentration (C1) must be greater then final consentration (C2).")
else:
  v1 = (c2 * v2) / c1
  solvent_volume = v2 - v1
  print(f"/nTo make {v2} ml of {c2} solution:")
  print(f"1. take {v1:.2f} ml of your stock solution (c1).")
  print(f"2. add {solvent_volume:.2f} ml of water/solvent.")
