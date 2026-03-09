# Panda dataframe
import pandas as pd
def import_csv(file_path):
    try:
        df = pd.read_csv(file_path)
        return df
    except FileNotFoundError:
        print("File not found")
        return None
def main():
    file_path = "Student_data.csv"
    df = import_csv(file_path)
    if df is not None:
        max_mark = df.loc[df['Marks'].idxmax()]
        min_mark = df.loc[df['Marks'].idxmin()]
        print("Highest marks:")
        print(max_mark)
        print("\nLowest marks:")
        print(min_mark)
main()
