#  dna nucleotide base counter 

dna_sequence = input("enter a dna sequence (e.g., ATGCGTA): ").upper()

a_count = dna_sequence.count("A")
t_count = dna_sequence.count("T")
g_count = dna_sequence.count("G")
c_count = dna_sequence.count("C")

print("?n--- dna base composition ---")
print("adenine (A):, a_count)
print("thymine (T):, t_count)
print("guanine (G):, g_count)
priint("cytosine (C):, c_count) 
print("total base pairs:", len(dna_sequence)) 
