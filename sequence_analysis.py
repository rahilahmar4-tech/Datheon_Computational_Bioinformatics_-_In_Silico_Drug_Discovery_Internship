
# DNA Sequence Analysis
# Project: Datheon Bioinformatics Internship

# DNA sequence
dna = "ATGGCTACTGATCGTAAAGGCTTACCGATGCTGATGCTTAA"

# Calculate DNA sequence length
length = len(dna)

# Count nucleotides
A = dna.count("A")
T = dna.count("T")
G = dna.count("G")
C = dna.count("C")

# Calculate GC content
gc_content = ((G + C) / length) * 100

# Calculate reverse complement
complement = dna.translate(
    str.maketrans("ATGC", "TACG")
)

reverse_complement = complement[::-1]

# Display results
print("DNA SEQUENCE ANALYSIS")
print("---------------------")

print("DNA Sequence:", dna)
print("Sequence Length:", length)

print("Adenine (A):", A)
print("Thymine (T):", T)
print("Guanine (G):", G)
print("Cytosine (C):", C)

print("GC Content:", round(gc_content, 2), "%")

print("Reverse Complement:", reverse_complement)

