
import sys
import os
import pandas as pd
import numpy as np

def topsis(input_file, weights, impacts, output_file):

    # File check
    if not os.path.exists(input_file):
        raise Exception("Input file not found")

    # INPUT (CSV or XLSX)
    if input_file.endswith(".csv"):
        df = pd.read_csv(input_file)
    elif input_file.endswith(".xlsx"):
        df = pd.read_excel(input_file)
    else:
        raise Exception("Input file must be .csv or .xlsx")

    if df.shape[1] < 3:
        raise Exception("Input file must contain 3 or more columns")

    data = df.iloc[:, 1:]

    # Numeric validation
    if not np.all(data.map(np.isreal)):
        raise Exception("Columns from 2nd to last must be numeric")

    weights = list(map(float, weights.split(",")))
    impacts = impacts.split(",")

    if len(weights) != data.shape[1] or len(impacts) != data.shape[1]:
        raise Exception("Weights, impacts and columns count mismatch")

    for i in impacts:
        if i not in ['+', '-']:
            raise Exception("Impacts must be + or -")

    # Normalization
    norm = np.sqrt((data ** 2).sum())
    norm_data = data / norm

    # Weighted
    weighted = norm_data * weights

    # Ideal best & worst
    ideal_best = []
    ideal_worst = []

    for i in range(len(impacts)):
        if impacts[i] == '+':
            ideal_best.append(weighted.iloc[:, i].max())
            ideal_worst.append(weighted.iloc[:, i].min())
        else:
            ideal_best.append(weighted.iloc[:, i].min())
            ideal_worst.append(weighted.iloc[:, i].max())

    # Distance
    d_best = np.sqrt(((weighted - ideal_best) ** 2).sum(axis=1))
    d_worst = np.sqrt(((weighted - ideal_worst) ** 2).sum(axis=1))

    score = d_worst / (d_best + d_worst)

    df["Topsis Score"] = score
    df["Rank"] = score.rank(ascending=False)

    
    if not output_file.endswith(".csv"):
        raise Exception("Output file must be .csv")

    df.to_csv(output_file, index=False)

def main():
    if len(sys.argv) != 5:
        print("Usage: topsis <input.(csv/xlsx)> <weights> <impacts> <output.csv>")
        sys.exit(1)

    _, input_file, weights, impacts, output_file = sys.argv
    topsis(input_file, weights, impacts, output_file)

