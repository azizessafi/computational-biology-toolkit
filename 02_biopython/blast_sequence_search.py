from Bio.Blast import NCBIWWW, NCBIXML
handle = NCBIWWW.qblast(
 "blastn",
 "refseq_rna",
 "NM_000558.5",
 hitlist_size=5,
)

record = NCBIXML.read(handle,)
handle.close()

for alignment in record.alignments:
  hsp = alignment.hsps[0]
  print("Description: ",alignment.title)
  print("Bit Score: ", hsp.bits)
  print("E-value: ", hsp.expect)
  length = hsp.align_length
  print("Length: ", length)
  identity = hsp.identities/length * 100
  print(f"Identity: {identity:.2f}%")
  print("-----------------------")