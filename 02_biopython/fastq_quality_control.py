from Bio.Seq import Seq
from Bio import SeqIO
from Bio.SeqRecord import SeqRecord

record1 = SeqRecord(
    Seq("ATGCCA"),
    id="Read_001",
    description="",
)
record2 = SeqRecord(
    Seq("GGCATT"),
    id="Read_002",
    description="",
)
record3 = SeqRecord(
    Seq("ATCGGC"),
    id="Read_003",
    description="",
)
records = [record1, record2, record3]
quality_scores = {
    "Read_001": [40, 38, 35, 40, 39, 37],
    "Read_002": [10, 15, 20, 12, 18, 15],
    "Read_003": [30, 35, 32, 38, 40, 35],
}
for record in records:
  record.letter_annotations["phred_quality"] = quality_scores[record.id]
SeqIO.write(records,"reads.fastq","fastq")
for record in SeqIO.parse("reads.fastq","fastq"):
  length = len(record.seq)
  dna = record.seq
  id = record.id
  score = record.letter_annotations["phred_quality"]
  average = sum(score)/len(score)
  minimum = min(score)
  print("ID: ", id)
  print("Sequence:", dna)
  print("Length: ", length)
  print(f"Average Quality: {average:.2f}")
  print("Minimum Quality: ", minimum)
  if average>=30:
    print("PASS")
  else:
    print("FAIL")
  print("--------------------------")
