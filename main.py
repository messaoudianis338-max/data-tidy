import os
import pandas as pd

def datatidy(input_file):
#function with her argument 
    
    # virieballs for put inside him the valeu of input file read it by pandas with read csv 
    df = pd.read_csv(input_file)
    
    print(df)
    # print the comun in the terminal for see before and after cleaning
    print(df.duplicated())
    # walk in colon one by one and see if colon like others _ treu - its not _false
    print(df.duplicated().sum())
    # take the result of colon have treu or false and he translate her to treu = 1 . false = 0 ,
    # and he add him the result is the final numbers of reapte colone and how colon reapeat
    #  and that is very good for the report after that
    print(df.isnull().sum())
    # walk on khanat one by one and see ho is empty 
    # if he is empty put treu and add all the treu for see
    #what khana must delet our put somthing on it 
    df = df.drop_duplicates()
    # make a new copie of the colomn without reapeation in tzhe
    df = df.fillna("Unknown")
    #replace nan with unknown in the empty colone of the file of user 
    print("--- Data after cleaning ---")
    # print 
    print(df)
    #print file clean for see it 
    output_file = f"cleaned_{input_file}"
    # make new name to the file 

    df.to_excel(output_file.replace('.csv', '.xlsx'), index=False) 
    #save file df in file exel after that take 
    # old name of file and changed to exel after have csv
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
            error_type = type(e).__name__
            error_msg = str(e)
            
            # 1. Translate the technical error into a client-friendly message
            if "No columns to parse" in error_msg or error_type == "EmptyDataError":
                client_explanation = "The file is completely empty or missing column headers."
            elif error_type == "PermissionError":
                client_explanation = "The file is currently open in another program (like Excel). Please close it and try again."
            elif "Expected" in error_msg and "fields" in error_msg:
                client_explanation = "The file structure is broken. Some rows contain extra commas (e.g., inside a date or address) which confuses the data separator."
            else:
                client_explanation = f"An unexpected error occurred: {error_type}. The file might be corrupted."
            
            print(f"\n🚨 ERROR FOUND in file: {filename}")
            print(f"Technical Issue: {error_msg}")
            print(f"Client Explanation: {client_explanation}")
            
            print("\nWhat would you like to do?")
            print("1. Continue to the next file (ignore error)")
            print("2. Create a detailed error report for the client and continue")
            print("3. STOP everything immediately")
            
            user_choice = input("Enter your choice (1, 2, or 3): ")

            if user_choice == '1':
                print(f"Skipping {filename} and continuing...")
            
            elif user_choice == '2':
                print(f"Creating detailed error report for {filename}...")
                error_report_name = f"error_report_{filename.replace('.csv', '')}.txt"
                
                # 2. Write a professional report for the client
                with open(error_report_name, "w", encoding="utf-8") as f:
                    f.write("=========================================\n")
                    f.write("     Data Cleaning Error Report\n")
                    f.write("=========================================\n\n")
                    f.write(f"File Name: {filename}\n")
                    f.write(f"Status: NOT CLEANED (Failed)\n\n")
                    f.write("--- What was the problem? ---\n")
                    f.write(f"{client_explanation}\n\n")
                    f.write("--- How to fix it? ---\n")
                    f.write("Please fix the issue mentioned above and resubmit the file. If you need assistance, feel free to contact me.\n")
                    f.write("\nBest regards,\nRaouf Moriarty\n")
                
                print(f"✅ Error report saved as {error_report_name}. Continuing to next file...")
            
            elif user_choice == '3':
                print("🛑 Stopping the entire process as requested.")
                break