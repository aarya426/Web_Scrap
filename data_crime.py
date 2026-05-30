import pandas as pd

# Instructions for manual download:
# 1. Visit: https://www.data.gov.in/resource/stateut-wise-number-indian-penal-code-ipc-crimes-2020-2022
# 2. Look for a download button (CSV, Excel, etc.)
# 3. Download the file and save it as 'crime_data_raw.csv' in this directory
# 4. Run this script

input_file = "NCRB_Table_1A.1.csv"
output_file = "NCRB_Table1_1A.csv"

try:
    # Read the manually downloaded CSV file
    df = pd.read_csv(input_file)
    
    print("Data loaded successfully!")
    print(f"Shape: {df.shape}")
    print(f"Columns: {list(df.columns)}")
    print("\nFirst 5 rows:")
    print(df.head())
    
    # Save processed data
    df.to_csv(output_file, index=False)
    print(f"\nProcessed data saved to {output_file}")
    
except FileNotFoundError:
    print(f"Error: {input_file} not found.")
    print("\nPlease follow these steps:")
    print("1. Visit: https://www.data.gov.in/resource/stateut-wise-number-indian-penal-code-ipc-crimes-2020-2022")
    print("2. Download the data (CSV format if available)")
    print("3. Save it as 'crime_data_raw.csv' in this directory")
    print("4. Run this script again")
except Exception as e:
    print(f"Error reading file: {e}")