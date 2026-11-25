import os
import pandas as pd

def datatidy(input_file):
    # 1. Read the file
    df = pd.read_csv(input_file)
    
    # 2. Calculate the exact metrics BEFORE cleaning
    duplicates_count = df.duplicated().sum()
    missing_values_count = df.isnull().sum().sum() # Total missing cells across all columns
    
    print(f"Found {duplicates_count} duplicates and {missing_values_count} missing values.")
    
    # 3. Clean the data
    df = df.drop_duplicates()
    df = df.fillna("Unknown")
    
    # 4. Save the cleaned Excel file
    output_file = f"cleaned_{input_file}"
    df.to_excel(output_file.replace('.csv', '.xlsx'), index=False)
    
    # 5. Create the dynamic professional success report
    report_file = f"report_{input_file.replace('.csv', '')}.txt"
    
    with open(report_file, "w", encoding="utf-8") as file:
        file.write("=========================================\n")
        file.write("     Data Cleaning Service Report\n")
        file.write("=========================================\n\n")
        file.write("Dear Client,\n\n")
        file.write("Thank you for choosing our data cleaning service. We have successfully processed your file.\n\n")
        file.write("Here is a summary of the actions taken to improve your data quality:\n\n")
        
        # Dynamic Duplicates Section
        if duplicates_count > 0:
            file.write("1. Duplicate Removal:\n")
            file.write(f"   - Issue: We identified {duplicates_count} duplicate rows in your dataset.\n")
            file.write("   - Action: These duplicates were removed.\n")
            file.write("   - Why: Removing duplicates ensures that your metrics and analysis are accurate, preventing overcounting of transactions or records.\n\n")
        else:
            file.write("1. Duplicate Removal:\n")
            file.write("   - Status: No duplicate rows were found. Your data was already clean in this regard.\n\n")
            
        # Dynamic Missing Values Section
        if missing_values_count > 0:
            file.write("2. Missing Values Handling:\n")
            file.write(f"   - Issue: We found {missing_values_count} missing/empty cells in your file.\n")
            file.write("   - Action: These empty cells were filled with the value 'Unknown'.\n")
            file.write("   - Why: Leaving cells empty can cause errors in future data analysis. Filling them with a standard placeholder preserves the structural integrity of your data.\n\n")
        else:
            file.write("2. Missing Values Handling:\n")
            file.write("   - Status: No missing values were found. Your data was complete.\n\n")
            
        file.write("The cleaned data has been saved as an Excel file (.xlsx) and is ready for your immediate use.\n\n")
        file.write("We highly appreciate your trust in our services. If you have any questions or require further adjustments, please do not hesitate to reach out.\n")


# ==========================================
# Main Loop (Interactive Error Handling)
# ==========================================
for filename in os.listdir("."):
    if filename.endswith(".csv") and not filename.startswith("cleaned_"):
        try:
            datatidy(filename)
        except Exception as e:
            error_type = type(e).__name__
            error_msg = str(e)
            
            if "No columns to parse" in error_msg or error_type == "EmptyDataError":
                client_explanation = "The file is completely empty or missing column headers."
            elif error_type == "PermissionError":
                client_explanation = "The file is currently open in another program (like Excel). Please close it and try again."
            elif "Expected" in error_msg and "fields" in error_msg:
                client_explanation = "The file structure is broken. Some rows contain extra commas which confuses the data separator."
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
                
                with open(error_report_name, "w", encoding="utf-8") as file:
                    file.write("=========================================\n")
                    file.write("     Data Cleaning Error Report\n")
                    file.write("=========================================\n\n")
                    file.write(f"File Name: {filename}\n")
                    file.write(f"Status: NOT CLEANED (Failed)\n\n")
                    file.write("--- What was the problem? ---\n")
                    file.write(f"{client_explanation}\n\n")
                    file.write("--- How to fix it? ---\n")
                    file.write("Please fix the issue mentioned above and resubmit the file. If you need assistance, feel free to contact us.\n")
                
                print(f"✅ Error report saved as {error_report_name}. Continuing to next file...")
            
            elif user_choice == '3':
                print("🛑 Stopping the entire process as requested.")
                break
            else:
                print("Invalid choice. Stopping for safety.")
                break