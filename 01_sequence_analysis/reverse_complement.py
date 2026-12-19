def reverse_complement(dna):
  uppercase_dna = dna.upper()
  complement = ""
  pairs = {
    "A" : "T",
    "T" : "A",
    "G" : "C",
    "C" : "G",
  }
  for base in uppercase_dna:
    complement+=pairs[base]
  reverse_complement = complement[::-1]
  return reverse_complement
print(reverse_complement("AAA"))
print(reverse_complement("GGCC"))
print(reverse_complement("atgc"))
