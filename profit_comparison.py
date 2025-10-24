import pandas as pd
import os

def compare_profit():
    """
    Reads financial data for 1H 2024 and 1H 2025, extracts 
    'Profit before tax', and prints a comparison table.
    """
    try:
        # Define file paths
        file_2024 = os.path.join('2024', '6M24_financial_highlights.csv')
        file_2025 = os.path.join('2025', '1H25_financial_highlights.csv')

        # Read the CSV files, setting the first column as the index
        df_2024 = pd.read_csv(file_2024, index_col=0)
        df_2025 = pd.read_csv(file_2025, index_col=0)

        # Extract 'Profit before tax' for the 6-month period
        profit_2024 = df_2024.loc['Profit before tax', '6M24']
        profit_2025 = df_2025.loc['Profit before tax', '6M25']

        # Create a comparison DataFrame
        comparison_data = {
            'Period': ['1H 2024', '1H 2025'],
            'Profit Before Tax (VND Bn)': [profit_2024, profit_2025]
        }
        comparison_df = pd.DataFrame(comparison_data)

        # Save the comparison table to a CSV file
        output_file = 'profit_comparison.csv'
        comparison_df.to_csv(output_file, index=False)
        print(f"Comparison table saved to {output_file}")

    except FileNotFoundError as e:
        print(f"Error: {e}. Please ensure the CSV files are in the correct directories.")
    except KeyError as e:
        print(f"Error: Column {e} not found. Please check the CSV file headers.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    compare_profit()
