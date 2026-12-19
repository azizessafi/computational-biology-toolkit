from Bio.Seq import Seq
from Bio import SeqIO
from Bio.SeqUtils import gc_fraction
from Bio.SeqRecord import SeqRecord

record1 = SeqRecord(
    Seq("ATGAAACCCGGGTAA"),
    id="HBB_001",
    description="Beta-globin example sequence",
)
record2 = SeqRecord(
    Seq("ATGGCCTTTTGA"),
    id="HBA_001",
    description="Alpha-globin example sequence",
)
record3 = SeqRecord(
    Seq("ATGCCCAAAGGGTAG"),
    id="INS_001",
    description="Insulin example sequence",
)
records = [record1, record2, record3]
SeqIO.write(records,"human_genes.fasta","fasta")
for record in SeqIO.parse("human_genes.fasta","fasta"):
  length = len(record.seq)
  gc = gc_fraction(record.seq) * 100
  rna = record.seq.transcribe()
  protein = record.seq.translate(to_stop=True)
  print("ID: ", record.id)
  print("Sequence:", record.seq)
  print("Length: ", length)
  print(f"GC Content: {gc:.2f}%")
  print("RNA: ", rna)
  print("Protein: ", protein)
  print("--------------------------")