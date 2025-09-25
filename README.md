# Advanced-Pandas-Techniques-for-Data-Processing-and-Performance
By working with real-world data, I’ll demonstrate how Pandas can efficiently handle and analyze complex, multi-file datasets typically encountered in data science projects.you’ll find it makes handling structured data much easier. It gives you flexible, intuitive tools to work with even the most complex datasets.

# How to run?
### STEPS:

Clone the repository

```bash
git clone https://github.com/jamshedfarzandpk/how-to-handle-large-csv-files-in-python-pandas-with-rows-classification.git
```
### STEP 01- Create a conda environment after opening the repository

```bash
conda create -n largecsv python=3.12 -y
```

```bash
conda activate largecsv
```

### STEP 02- install the requirements
```bash
pip install -r requirements.txt --use-pep517

```
### STEP 03- extract the all zip file in the data folder
```bash
calendar.csv, listings.csv, and reviews.csv

```
### STEP 04- run the following command
```bash
python main.py

```

### STEP 05- Screenshots of the app results:
Screenshot of the app results after running the main.py file:
1.after reading the csv files in chunks
![Screenshot](./data/chunks.png)
2.after adding progress bar
![Screenshot](./data/progress.png)
![Screenshot](./data/progress.webp)
3. Day and Month columns populated simultaneously
![Screenshot](./data/months.webp)
4. Perform Complex Merging with merge() and indicator=True
![Screenshot](./data/merge.webp)
5. Segmenting Data into Price Brackets Using pd.cut()
![Screenshot](./data/count.webp)
6. Day Cross-Tabulation Analysis of Prices and Room Types
![Screenshot](./data/crosstab.webp)