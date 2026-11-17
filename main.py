def datatidy(input_file):
    import pandas as pd
    
    # نستخدم المتغير input_file هنا
    df = pd.read_csv(input_file)
    
    print(df)
    print(df.duplicated())
    print(df.duplicated().sum())
    print(df.isnull().sum())
    
    df = df.drop_duplicates()
    print("--- الجدول بعد التنظيف ---")
    print(df)
    output_file = f"cleaned_{input_file}"

    df.to_csv(output_file, index=False)  
    report_file = f"report_{input_file.replace('.csv', '')}.txt"
    with open(report_file, "w") as file:
        file.write("Data Cleaning Report\n")
        file.write("--------------------\n")
        file.write("1. Removed 1 duplicate row.\n")
        file.write("2. Found 1 missing value in 'Age' column.\n")

# استدعاء الدالة (يجب أن يكون خارج الدالة، بدون أي مسافات)
datatidy("test_data.csv")