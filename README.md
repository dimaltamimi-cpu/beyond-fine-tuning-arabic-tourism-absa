# Arabic Tourism Aspect-Based Sentiment Analysis
IS 0661 Text Mining – Research Project
Team: Fatima Almabkhout, Danah Altamimi, Abeer Alotaibi
Supervisor: Dr. Sonia Hashish
Code repository: https://github.com/dimaltamimi-cpu/beyond-fine-tuning-arabic-tourism-absa

## Contents
- Paper: Beyond Fine-Tuning LLMs and Cross-Domain Robustness for Arabic Tourism Aspect-Based Sentiment Analysis.pdf
- 1_code/: Kaggle notebook, requirements and make_makkah.py (builds Makkah_Hotels_raw.xlsx)
- 2_data/: tourism splits, hotel data and dataset card
- 3_annotation/: hotel annotation guide, annotator files, kappa and final labels
- 4_results/: metrics, predictions and model outputs
- 5_figures/: figures produced by the notebook
- 6_error_analysis/: LLM error log and manual error analysis

## How to reproduce
Run the Kaggle notebook (1_code/) on a GPU with Internet enabled. Attach the tourism workbook golden_data_set_processed_google_reviews-2.xlsx from Zenodo (https://zenodo.org/records/17011574). Trained model checkpoints are not included because of their size; keep REUSE_TRAINING = False to retrain all models. For hotel evaluation attach 2_data/Makkah_Hotels_raw.xlsx and 3_annotation/annotator_A_filled.xlsx, annotator_B_filled.xlsx and hotel_gold.xlsx. See the dataset card and final comparison CSV. AI assistance was used for code review and writing support.
To rebuild 2_data/Makkah_Hotels_raw.xlsx, run 1_code/make_makkah.py with LSAHR_Unbalanced.xlsx (https://github.com/mnskaho/LSAHR_dataset) and 2_data/excluded_source_rows.csv.
