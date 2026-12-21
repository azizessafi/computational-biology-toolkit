from Bio import Align
seq1 = "ATGCGTACCGTAA"
seq2 = "ATGCGACCGTAA"
aligner = Align.PairwiseAligner()
aligner.mode = "global"
aligner.match_score = 2
aligner.mismatch_score = -1
aligner.open_gap_score = -2
aligner.extend_gap_score = -0.5

alignment=aligner.align(seq1,seq2)
best = alignment[0]
print(best)
print("Global Best Score: ", best.score)

aligner.mode = "local"
local_alignment = aligner.align(seq1, seq2)
local_best = local_alignment[0]
print(local_best)
print("Local Alignment Score:", local_best.score)