dna = "ATGCGGCCATGCTAGGCTAA"
length = len(dna)
counts = {
    "A" : dna.count("A"),
    "T" : dna.count("T"),
    "G" : dna.count("G"),
    "C" : dna.count("C"),
}
GC_content = (counts["G"] + counts["C"])/length*100
AT_content = (counts["A"] + counts["T"])/length*100
print(counts)
print("Sequence length:", length)
print("Nucleotide counts:", counts)
print("GC content: ", round(GC_content, 2), "%")
print("AT content: ", round(AT_content, 2), "%")
