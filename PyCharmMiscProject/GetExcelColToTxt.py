import pandas as pd

# --- USER CONFIGURATION START ---

# 1. Name of your Excel file (must be in the same folder or provide the full path)
EXCEL_FILE_PATH = 'your_data_file.xlsx'

# 2. Name of the sheet (use 0 for the first sheet, or the sheet name as a string)
SHEET_NAME = 'Sheet1'

# 3. Name of the column you want to extract (must match the Excel column header exactly)
COLUMN_NAME = 'Stock_Ticker'

# 4. Name of the output text file
OUTPUT_FILE_PATH = 'extracted_column_data.txt'


# --- USER CONFIGURATION END ---


def extract_column_to_txt(excel_path, sheet, column, output_path):
    """
    Reads an Excel file, extracts values from a specified column,
    and writes them to a text file, one value per line.
    """
    try:
        # Read the Excel file into a pandas DataFrame
        df = pd.read_excel(excel_path, sheet_name=sheet)

        # Check if the column exists
        if column not in df.columns:
            print(f"Error: Column '{column}' not found in the Excel sheet.")
            print(f"Available columns are: {list(df.columns)}")
            return

        # Extract the desired column and convert it to a simple list of strings
        # .astype(str) handles mixed data types gracefully
        column_values = df[column].astype(str).tolist()

        # --- CORRECTED WRITING LOGIC ---
        with open(output_path, 'w') as f:
            for value in column_values:
                # Write each value followed by a newline character,
                # ensuring there are no quotes or extra delimiters.
                f.write(value + '\n')

        print(f"\n✅ Success: Data from column '{column}' has been saved to '{output_path}'.")
        print(f"Total rows written: {len(column_values)}")

    except FileNotFoundError:
        print(f"\nError: The file '{excel_path}' was not found. Check the path.")
    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}")


if __name__ == '__main__':
    extract_column_to_txt(
        EXCEL_FILE_PATH,
        SHEET_NAME,
        COLUMN_NAME,
        OUTPUT_FILE_PATH
    )