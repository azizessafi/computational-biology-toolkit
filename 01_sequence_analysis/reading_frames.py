rna = "AUGGCCAAUGGGUAA"

for frame in range(3):
    frame_codons = []
    for i in range(frame, len(rna), 3):
        codon = rna[i:i+3]
        if len(codon) == 3:
            frame_codons.append(codon)
    print("Frame ", frame + 1, ": ", frame_codons)