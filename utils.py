import pandas as pd
import pandas as pd

def load_data(file_path):
    try:
        df = pd.read_csv(file_path)

        numeric_columns = [
            "Year",
            "CO2_Emissions",
            "Temperature_Change",
            "Forest_Area",
            "Renewable_Energy",
            "Population",
            "Air_Quality_Index",
            "Rainfall",
            "Average_Temperature"
        ]

        for column in numeric_columns:
            df[column] = pd.to_numeric(df[column], errors="coerce")

        print("✅ Dataset loaded successfully!\n")
        return df

    except FileNotFoundError:
        print("❌ Dataset not found.")
        return None

def dataset_info(df):
    """
    Display basic information about the dataset.
    """
    print("=" * 50)
    print("📊 DATASET INFORMATION")
    print("=" * 50)

    print(f"\nTotal Rows    : {df.shape[0]}")
    print(f"Total Columns : {df.shape[1]}")

    print("\nColumn Names:")
    print(df.columns.tolist())

    print("\nData Types:")
    print(df.dtypes)


def missing_values(df):
    """
    Display missing values in each column.
    """
    print("\n" + "=" * 50)
    print("🔍 MISSING VALUES")
    print("=" * 50)

    print(df.isnull().sum())


def statistical_summary(df):
    """
    Display statistical summary of numerical columns.
    """
    print("\n" + "=" * 50)
    print("📈 STATISTICAL SUMMARY")
    print("=" * 50)

    print(df.describe())


def preview_data(df, rows=5):
    """
    Display the first few rows of the dataset.
    """
    print("\n" + "=" * 50)
    print(f"📄 FIRST {rows} ROWS")
    print("=" * 50)

    print(df.head(rows))