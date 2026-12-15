
# ==========================================================
# DNA SEQUENCE MATCHER AND ANALYZER
# Lesson 17: Complete DNA Analysis Report with KMP
# ==========================================================


# STEP 1: BUILD LPS ARRAY

def build_lps(pattern):

    lps = [0] * len(pattern)

    length = 0
    i = 1

    while i < len(pattern):

        if pattern[i] == pattern[length]:

            length += 1
            lps[i] = length
            i += 1

        else:

            if length != 0:
                length = lps[length - 1]

            else:
                lps[i] = 0
                i += 1

    return lps


# STEP 2: KMP SEARCH

def kmp_search(dna, pattern):

    lps = build_lps(pattern)

    positions = []

    i = 0
    j = 0

    while i < len(dna):

        if dna[i] == pattern[j]:

            i += 1
            j += 1

        if j == len(pattern):

            positions.append(i - j)
            j = lps[j - 1]

        elif i < len(dna) and dna[i] != pattern[j]:

            if j != 0:
                j = lps[j - 1]

            else:
                i += 1

    return positions


# STEP 3: GET DNA INPUT

dna = input("Enter DNA Sequence: ").strip().upper()

valid_bases = "ATGC"


# STEP 4: VALIDATE DNA

if not dna:

    print("Error: DNA sequence cannot be empty.")

elif any(base not in valid_bases for base in dna):

    print("Error: Invalid DNA sequence.")

else:

    # STEP 5: GET OPTIONAL SEARCH PATTERN

    pattern = input(
        "Enter Search Pattern (optional): "
    ).strip().upper()

    # STEP 6: DNA BASE COUNTING

    total = len(dna)

    a = dna.count("A")
    t = dna.count("T")
    g = dna.count("G")
    c = dna.count("C")

    # STEP 7: GC AND AT CONTENT

    gc = ((g + c) / total) * 100
    at = ((a + t) / total) * 100

    # STEP 8: COMPLEMENTARY DNA

    complement = ""

    for base in dna:

        if base == "A":
            complement += "T"

        elif base == "T":
            complement += "A"

        elif base == "G":
            complement += "C"

        elif base == "C":
            complement += "G"

    # STEP 9: REVERSE COMPLEMENT

    reverse_complement = complement[::-1]

    # STEP 10: KMP PATTERN SEARCH

    search_report = ""

    if not pattern:

        search_report = """
KMP PATTERN SEARCH
============================

Pattern search skipped.
No search pattern provided.
"""

    elif any(base not in valid_bases for base in pattern):

        search_report = """
KMP PATTERN SEARCH
============================

Error: Invalid search pattern.
Please use only A, T, G, and C.
DNA analysis continued successfully.
"""

    elif len(pattern) > len(dna):

        search_report = f"""
KMP PATTERN SEARCH
============================

Search Pattern: {pattern}
Pattern Not Found!
Search pattern is longer than DNA sequence.
"""

    else:

        positions = kmp_search(dna, pattern)

        if positions:

            search_report = f"""
KMP PATTERN SEARCH
============================

Search Pattern: {pattern}
Pattern Found!
Total Occurrences: {len(positions)}
Matching Positions: {positions}
"""

        else:

            search_report = f"""
KMP PATTERN SEARCH
============================

Search Pattern: {pattern}
Pattern Not Found!
"""

    # STEP 11: GENERATE COMPLETE REPORT

    report = f"""
DNA ANALYSIS REPORT
========================================

ORIGINAL DNA SEQUENCE
----------------------------------------

DNA Sequence: {dna}
Sequence Length: {total}


DNA BASE COUNTING
----------------------------------------

Adenine (A): {a}
Thymine (T): {t}
Guanine (G): {g}
Cytosine (C): {c}


DNA CONTENT ANALYSIS
----------------------------------------

GC Content: {gc:.2f}%
AT Content: {at:.2f}%


COMPLEMENTARY DNA
----------------------------------------

{complement}


REVERSE COMPLEMENT
----------------------------------------

{reverse_complement}


{search_report}

DNA Analysis Completed Successfully!
========================================
"""

    # STEP 12: SAVE REPORT

    with open("dna_analysis_report.txt", "w") as file:

        file.write(report)

    # STEP 13: DISPLAY RESULTS

    print("\n========== DNA ANALYSIS ==========")

    print("DNA Sequence:", dna)
    print("Sequence Length:", total)

    print("Adenine:", a)
    print("Thymine:", t)
    print("Guanine:", g)
    print("Cytosine:", c)

    print("GC Content: {:.2f}%".format(gc))
    print("AT Content: {:.2f}%".format(at))

    print("Complementary DNA:", complement)
    print("Reverse Complement:", reverse_complement)

    print("\n========== KMP SEARCH RESULTS ==========")

    if not pattern:

        print("Pattern search skipped.")

    elif any(base not in valid_bases for base in pattern):

        print("Invalid search pattern.")

    elif len(pattern) > len(dna):

        print("Pattern Not Found!")

    else:

        positions = kmp_search(dna, pattern)

        if positions:

            print("Pattern Found!")
            print("Total Occurrences:", len(positions))
            print("Matching Positions:", positions)

        else:

            print("Pattern Not Found!")

    print("\nReport saved successfully!")
    print("File Name: dna_analysis_report.txt")
