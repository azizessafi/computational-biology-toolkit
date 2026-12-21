from Bio import SeqIO
from Bio.SeqUtils import gc_fraction
import pandas as pd

results = []
for record in SeqIO.parse("reads.fastq", "fastq"):
  length = len(record.seq)
  dna = str(record.seq)
  read_id = record.id
  score = record.letter_annotations["phred_quality"]
  average = sum(score) / len(score)
  minimum = min(score)
  gc_content = gc_fraction(record.seq) * 100
  results.append({
    "id": read_id,
    "length": length,
    "sequence": dna,
    "average": average,
    "minimum": minimum,
    "gc_content": gc_content
})
df = pd.DataFrame(results)

filtered_df = df[df["average"] >= 30]
df.to_csv("sequencing_analysis.csv", index=False)
filtered_df.to_csv("high_quality_reads.csv", index=False)

print("--- Complete DataFrame ---")
display(df)
print("\n--- High Quality Reads (Average Q >= 30) ---")
display(filtered_df)