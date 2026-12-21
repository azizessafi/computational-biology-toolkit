from Bio import Entrez, SeqIO
Entrez.email = input("Enter your email: ")
handle = Entrez.efetch(
    db = "nuccore",
    id = "NM_000558.5",
    rettype = "gb",
    retmode = "text",
)
record = SeqIO.read(handle,"genbank")
handle.close()
print(record.id)
print(record.description)
print(len(record.seq))
for feature in record.features:
  print("Type: ", feature.type)
  print("Location: ", feature.location)
  if feature.type == "CDS":
    print("Protein ID: ",feature.qualifiers["protein_id"])
    print("Protein Translation: ", feature.qualifiers["translation"])
    cds = feature.extract(record.seq)
    print("Nucleotide Sequence: ", cds)
    print("Sequence length: ", len(cds))
SeqIO.write(record, "HBA1.gb", "gb")