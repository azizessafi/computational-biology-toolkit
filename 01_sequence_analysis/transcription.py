def transcribe(dna):
  dna = dna.upper()
  rna = dna.replace("T", "U")
  return rna
dna=input("Enter a DNA sequence: ")
print("RNA Sequence:", transcribe(dna))
