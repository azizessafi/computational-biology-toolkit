def translate(rna):
  genetic_code = {
      "AUG": "M",
      "UUU": "F",
      "GCC": "A",
      "GGG": "G",
      "UAG": "*"
  }
  protein = ""
  rna = rna.upper()
  for i in range(0, len(rna), 3):
    codon = rna[i:i+3]
    amino_acid = genetic_code[codon]

    if amino_acid == "*":
      break

    protein += amino_acid
  return protein
rna = input("Enter RNA sequence: ")

print(translate(rna))
