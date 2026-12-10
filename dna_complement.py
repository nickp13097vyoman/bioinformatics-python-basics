#  dna complementary strand generator 

dna_strand = input("enter a dna template strand (e.g., ATGC): "). upper()
complement = "" 

for base in dna_strand:
  if base == "A":
    complement += "T"
  elif base == "T": 
  complement += "A"
elif base == "G": 
complement += "C" 
elif base == "C" 
complement += "G" 
else: 
complement += "?" 

print("templet strand:    ", dna_strand) 
print("complementary strand:", complement) 
