from Bio.Seq import Seq
from Bio.SeqUtils import gc_fraction

dna_str = input("Enter DNA sequence: ")
dna = Seq(dna_str.upper())

print("Sequence:", len(dna))
print("Complement:", dna.complement())
print("Reverse Complement:", dna.reverse_complement())
print("Transcribed RNA:", dna.transcribe())
print("Translated Protein:", dna.translate(to_stop=True))

gc_content = gc_fraction(dna) * 100
print(f"GC Content: {gc_content:.2f}%")