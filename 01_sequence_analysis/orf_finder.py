def find_orf(dna):
  dna = dna.upper()
  start = dna.find("ATG")
  if start != -1:
    # "ATG" was found
    stop_codons = ["TAA", "TAG", "TGA"]
    for i in range(start, len(dna), 3):
      codon = dna[i:i+3]
      if codon in stop_codons:
        orf = dna[start:i+3]
        return orf
  return None

dna = input("Enter DNA Sequence: ")
print(find_orf(dna))