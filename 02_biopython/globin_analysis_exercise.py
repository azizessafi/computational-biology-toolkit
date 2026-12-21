from Bio import Entrez, SeqIO
from Bio.SeqUtils import gc_fraction
from Bio import Align
import pandas as pd

genes = {
    "HBA1": "NM_000558.5",
    "HBB": "NM_000518.5"
}

Entrez.email = input("Enter your e-mail: ")

handle = Entrez.efetch(
    db = "nuccore",
    id = f"{genes['HBA1']},{genes['HBB']}",
    rettype = "gb",
    retmode = "text",
)

records = list(SeqIO.parse(handle, "genbank"))
handle.close()
results = []
cds_sequences = {}
for record in records:
    id = record.id
    description = record.description
    length = len(record.seq)
    print(f"=== {id} ({description}) ===")
    print("Length:", length)
    gc_content = gc_fraction(record.seq) * 100
    print(f"GC Content: {gc_content:.2f}%")

    for feature in record.features:
        # Check feature.type instead of the feature object directly
        if feature.type == "CDS":
            cds = feature.extract(record.seq)
            cds_string = str(cds)
            cds_sequences[id] = cds_string
            print("CDS Sequence:", cds)
            cds_length = len(cds)
            print("CDS Length:", cds_length)
            if "translation" in feature.qualifiers:
                translation = feature.qualifiers["translation"][0]
                protein_length = len(translation)
                print("Translation:", translation)
                print("Protein Length:", protein_length)

                results.append({
                    "id": id,
                    "length": length,
                    "gc_content": gc_content,
                    "cds_length": cds_length,
                    "protein_length": protein_length,
                })
    print("---------------------------------------------\n")

df = pd.DataFrame(results)
sorted_df = df.sort_values(by="gc_content", ascending=False)
sorted_df.to_csv("globin_analysis.csv", index=False)
SeqIO.write(records, "globin_sequences.fasta", "fasta")
display(sorted_df)

cds1 = cds_sequences[genes["HBA1"]]
cds2 = cds_sequences[genes["HBB"]]
aligner = Align.PairwiseAligner()
aligner.mode = "global"

aligner.match_score = 2
aligner.mismatch_score = -1
aligner.open_gap_score = -2
aligner.extend_gap_score = -0.5

alignment = aligner.align(cds1,cds2)
best = alignment[0]
print(best)
print("Global best score: ", best.score)