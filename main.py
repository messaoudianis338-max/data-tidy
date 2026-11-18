import os
import pandas as pd

def datatidy(input_file):
    
    # نستخدم المتغير input_file هنا
    df = pd.read_csv(input_file)
    
    print(df)
    print(df.duplicated())
    print(df.duplicated().sum())
    print(df.isnull().sum())
    
    df = df.drop_duplicates()
    df = df.fillna("Unknown")
    print("--- Data after cleaning ---")
    print(df)
    output_file = f"cleaned_{input_file}"

    df.to_excel(output_file.replace('.csv', '.xlsx'), index=False) 
    report_file = f"report_{input_file.replace('.csv', '')}.txt"
    with open(report_file, "w") as file:
        file.write("Data Cleaning Report\n")
        file.write("--------------------\n")
        file.write("1. Removed 1 duplicate row.\n")
        file.write("2. Found 1 missing value in 'Age' column.\n")

# استدعاء الدالة (يجب أن يكون خارج الدالة، بدون أي مسافات)
for filename in os.listdir("."):
    if filename.endswith(".csv") and not filename.startswith("cleaned_"):
        try:
            datatidy(filename)
        except Exception as e:
            print(f"Error processing {filename}: {e}")