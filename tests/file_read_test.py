# DNA FILE VALIDATION

with open("sample_dna.txt", "r") as file:

    dna = file.read()

dna = dna.strip().upper()

print("========== DNA FILE VALIDATION ==========")

print("DNA Sequence:", dna)

valid_bases = "ATGC"

if not dna:

    print("Error: DNA file is empty.")

elif any(base not in valid_bases for base in dna):

    print("Invalid DNA Sequence!")

else:

    print("Valid DNA Sequence!")

print("Sequence Length:", len(dna))

print("=========================================")