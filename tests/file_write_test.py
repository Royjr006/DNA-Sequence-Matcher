
# DNA FILE WRITING TEST

report = """DNA ANALYSIS REPORT
============================

DNA Sequence: ATGCGATCGATCGGCTA
Sequence Length: 17

Adenine (A): 4
Thymine (T): 4
Guanine (G): 5
Cytosine (C): 4

GC Content: 52.94%
AT Content: 47.06%

DNA Analysis Completed Successfully!
"""

with open("dna_analysis_report.txt", "w") as file:

    file.write(report)

print("DNA analysis report saved successfully!")
print("File Name: dna_analysis_report.txt")
