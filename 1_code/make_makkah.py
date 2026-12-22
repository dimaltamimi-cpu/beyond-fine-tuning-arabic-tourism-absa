import pandas as pd

# 1. Read the original LSAHR file
raw = pd.read_excel('LSAHR_Unbalanced.xlsx')

# 2. Keep Makkah hotels only
makkah = raw[raw['country'] == 'مكة المكرمة'].copy()

# 3. Record the row number of each review in the original file
makkah['source_reference'] = ('https://github.com/mnskaho/LSAHR_dataset | LSAHR_Unbalanced.xlsx row '
                              + (makkah.index + 2).astype(str))

# 4. Exclude the 200 reviews that were included in an earlier draft of the annotation file
excluded = pd.read_csv('excluded_source_rows.csv')
makkah = makkah[~(makkah.index + 2).isin(excluded['source_row'])]

# 5. Keep the needed columns only (username and nationality are dropped)
makkah['city'] = 'مكة المكرمة'
makkah = makkah[['review', 'city', 'source_reference', 'hotel_name']]

makkah.to_excel('Makkah_Hotels_raw.xlsx', index=False)
print(len(makkah), 'reviews saved')
