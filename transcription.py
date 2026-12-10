#  DNA to mRNA Transcription simulator 

dna_sequence = input("enter a DNA coding strand: ").upper()
mrna_sequence = dna_sequence.replace("T", "U")


print("dna strand: ", dna_sequence)
print("mrna strand:", mrna_sequence) 
