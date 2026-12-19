from Bio.Seq import Seq
from Bio.SeqUtils import gc_fraction
from Bio.SeqRecord import SeqRecord

dna = Seq("ATGAAACCCGGGTAA")
record = SeqRecord(
    dna,
    id="HBB_001",
    name="HBB",
    description="Beta-globin example sequence",
)
print("ID:", record.id)
print("Name:", record.name)
print("Description:", record.description)
print("Sequence:", record.seq)
print("Transcribed:", record.seq.transcribe())
print("Length:", len(record.seq))
print("Translated:", record.seq.translate(to_stop=True))
print(f"GC Content: {gc_fraction(record.seq) * 100:.2f}%")