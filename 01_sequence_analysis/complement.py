dna = "ATGCGTACCGAT"
pairs = {
    "A" : "T",
    "T" : "A",
    "G" : "C",
    "C" : "G",
}
complement = ""

for base in dna:
  complement += pairs[base]
GC_content_original = (dna.count("G") + dna.count("C"))/len(dna)*100
GC_content_complement= (complement.count("G") + complement.count("C"))/len(complement)*100
print("GC content original:", round(GC_content_original, 2), "%")
print("GC content complement:", round(GC_content_complement, 2), "%")
print("Original: ", dna)
print("Complement", complement)
