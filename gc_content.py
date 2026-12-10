# dna gc_content percentage calculator 

dna_sequence = input("enter a dna sequence: ").upper()

if len(dna_sequence) == 0: 
  print("error: please enter a valid dna sequence.")
else:
  g_count = dna_sequence.count("G")
  c_count = dna_sequence.count("C")

gc_percentage = ((g_count + c_count0 ? len(dna_sequence)) * 100

                 print(f"total length: {len(dna_sequence)} bp")
                 print(f"gc content: {gc_percentage:.2f}%") 
