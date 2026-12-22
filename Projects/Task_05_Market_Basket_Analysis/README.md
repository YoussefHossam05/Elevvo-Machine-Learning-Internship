# Market Basket Analysis for Product Bundling

## Overview

Task 5 of the Elevvo Machine Learning Internship.

This project uses association rule mining to identify
frequently co-purchased products and recommend bundles.

## Dataset

- Source: UCI Online Retail Dataset
- Original records: 541,909
- Cleaned records: 527,795
- Transactions: 19,776
- Unique product descriptions: 4,009

https://archive.ics.uci.edu/dataset/352/online+retail

## Methodology

- Data cleaning and transaction preprocessing
- Sparse basket encoding
- Apriori frequent itemset mining
- Association rule generation
- Support, confidence, and lift evaluation
- Product bundle recommendations

Cancelled invoices, invalid quantities, missing descriptions,
non-positive prices, and selected administrative codes
were excluded.

## Results

- Minimum support: 0.02
- Minimum confidence: 0.40
- Maximum observed lift: approximately 18.23

Strong associations were found among Regency Teacup
products and Gardeners Kneeling Pads.

## Bonus: Cross-Country Analysis

Association rules were compared between the United Kingdom
and Germany.

Common patterns included alarm clocks, jumbo bags,
and lunch bags.

## Technologies

Python, Pandas, NumPy, Mlxtend, Openpyxl,
Matplotlib, Seaborn, and Jupyter Notebook.

## How to Run

1. Install dependencies from the root requirements.txt.
2. Download and extract Online Retail.xlsx.
3. Place the dataset in this project directory.
4. Open market_basket_analysis.ipynb.
5. Restart the kernel and run all cells.

## Limitations

Association rules do not establish causation or
guarantee that promotions will increase sales.

## Author

Youssef Hossam Eldein Shafey Zaki
