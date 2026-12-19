def substitution(dna, position, base):
  dna = dna.upper()
  mutated = dna[:position-1] + base + dna[position:]
  return mutated
def insertion(dna, position, base):
  dna = dna.upper()
  mutated = dna[:position-1] + base + dna[position-1:]
  return mutated
def deletion(dna, position):
  dna = dna.upper()
  mutated = dna[:position-1] + dna[position:]
  return mutated

dna = input("Enter DNA sequence: ")
position = int(input("Enter position: "))
base = input("Enter base: ").upper()
print(substitution(dna, position, base))
print(insertion(dna, position, base))
print(deletion(dna, position))