# bar graph
import pandas as pd
import matplotlib.pyplot as plt
def import_csv_file(file_path):
    try:
        df=pd.read_csv(file_path)
        return df
    except FileNotFoundError:
        print("File not found.Please check the file path")
        return None
def main():
    file_path="Student_data.csv"
    df=import_csv_file(file_path)
    print(df)
    plt.bar(df['Name'],df['Marks'],color=['blue','red'])
    plt.xlabel("Student name")
    plt.ylabel("Marks")
    plt.title("Bar graph of student marks")
    plt.savefig('student.pdf')
    plt.show()
    filtered_df=df[(df['Age']>=18)&(df['Age']<=20)]
    print("\nFiltered data(Age 18-20):")
    plt.bar(filtered_df['Name'],filtered_df['Marks'],color=['blue','red'])
    plt.xlabel("Student name")
    plt.ylabel("Marks")
    plt.title("Bar graph of student marks")
    plt.savefig('filtered_student.pdf')
    plt.show()
    filtered_df.to_csv("filtered students.csv",index=False)
    print("\nFiltered records exported to 'filtered_students.csv'")
main()
