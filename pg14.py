# pivot table
import pandas as pd
def import_csv(file_path):
    try:
        df = pd.read_csv(file_path)
        return df
    except FileNotFoundError:
        print("File not found.")
        return None
def main():
    file_path = "Student_data.csv"
    df = import_csv(file_path)
    
    if df is not None:
        print("--- Student Data ---")
        print(df)
        print("\n")
        pivot_table = pd.pivot_table(df,values='Marks',index='Grade',columns='Age',aggfunc='count', fill_value=0)
        print("--- Pivot Table (Marks by Grade and Age) ---")
        print(pivot_table)
main()
