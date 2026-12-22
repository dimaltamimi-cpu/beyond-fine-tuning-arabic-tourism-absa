# Dataset card
Source: Arabic Google Maps Reviews Dataset for Tourism in Saudi Arabia (Zenodo 17011574).
Reference: https://doi.org/10.3390/data10110168
Original records: 3543. Retained records: 3538.
Split sizes: 2477 train, 532 validation, 529 test.
Labels: Negative, Neutral, Positive, Not mentioned.
Text field: processed_reviews; the ablation measures additional normalization only.
License: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/), as listed in the Zenodo record.
Label counts:
                    Negative  Neutral  Positive  Not mentioned
price                    916       70       133           2419
cleanliness              162        6       313           3057
facilities               413      111       763           2251
staff_service            219       13       431           2875
environment              346      122      2694            376
overall_experience       548      231      1460           1299

## Hotel data (test only)
Source: Large-Scale Arabic Hotel Reviews (LSAHR), file LSAHR_Unbalanced.xlsx (292,461 reviews).
Reference: https://github.com/mnskaho/LSAHR_dataset
Filtering:
- Kept reviews where country = مكة المكرمة (35,588 reviews).
- Excluded 200 reviews that were included in an earlier draft of the annotation file (35,388 reviews remain; row numbers in excluded_source_rows.csv).
- Removed username and nationality; kept the review text, city, hotel name and the row number in the original file (source_reference).
- Output: Makkah_Hotels_raw.xlsx.
Sampling: 200 reviews drawn at random (seed 48) after removing duplicates and any review that appears in the tourism data.
Annotation: the first 100 reviews were labelled independently by two annotators (mean Cohen's kappa = 0.65); the remaining 100 were labelled jointly by the three team members, who discussed each review and agreed on its labels. Final labels: hotel_gold.xlsx.
License: CC BY-NC 4.0 (https://creativecommons.org/licenses/by-nc/4.0/). Data by Lagrini et al. (2026); we filtered and modified it as described above.
Label counts:
                    Negative  Neutral  Positive  Not mentioned
price                     15        1         6            178
cleanliness                6        2        55            137
facilities                44       17        62             77
staff_service             24        6        99             71
environment               22        5        58            115
overall_experience         4        0        39            157
