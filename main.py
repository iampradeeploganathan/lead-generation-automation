import pandas as pd
import os
import argparse
from datetime import datetime
import requests


def load_data(file_path):
    """Loading dataset from CSV file"""
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")
    return pd.read_csv(file_path)


def transform_data(df):
    """Transforming dataset into required format"""
    required_cols = ["Organization", "Link"]

    for col in required_cols:
        if col not in df.columns:
            raise ValueError(f"Missing required column: {col}")

    df = df[["Organization", "Link"]]

    df.rename(columns={
        "Organization": "Name",
        "Link": "Website"
    }, inplace=True)

    df["Location"] = "India"

    return df


def generate_email(url):
    """Generating email address from website URL"""
    if pd.isna(url) or url == "Not Available":
        return "Not Available"

    domain = str(url).replace("https://", "").replace("http://", "").split("/")[0]
    return f"info@{domain}"

def get_country_info(country):
    """Fetching country info using public API"""
    try:
        url = f"https://restcountries.com/v3.1/name/{country}"
        response = requests.get(url, timeout=5)

        if response.status_code == 200 and response.json():
            data = response.json()[0]
            capital = data.get("capital", ["Not Available"])[0]
            region = data.get("region", "Not Available")
            return f"{country} ({region}, Capital: {capital})"

    except Exception:
        pass

    return country


def enrich_data(df):
    """Adding email column"""
    df["Email"] = df["Website"].apply(generate_email)
    return df


def clean_data(df):
    """Cleaning the dataset"""
    df.drop_duplicates(subset="Name", inplace=True)
    df.fillna("Not Available", inplace=True)
    return df


def finalize_data(df, limit):
    """Final formatting"""
    df = df.head(limit)
    df = df[["Name", "Email", "Website", "Location"]]
    return df


def save_data(df, output_path):
    """Saving data to Excel"""
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_excel(output_path, index=False)


def main(input_file, output_file, limit):
    print("🚀 Starting lead generation pipeline...")
    start_time = datetime.now()

    df = load_data(input_file)
    df = transform_data(df)
    location_info = get_country_info("India")
    df["Location"] = location_info
    df = enrich_data(df)
    df = clean_data(df)
    df = finalize_data(df, limit)

    save_data(df, output_file)

    end_time = datetime.now()

    print("Lead generation completed!")
    print(f"Output saved at: {output_file}")
    print(f"Execution time: {end_time - start_time}")


if __name__ == "__main__":
    # Initializing argument parser for command-line execution
    parser = argparse.ArgumentParser(description="Lead Generation Automation Script")

    # Defining input file argument with default CSV path
    parser.add_argument(
        "--input",
        type=str,
        default="Non Profit Org.csv",
        help="Path to input CSV file"
    )

    # Defining output file argument with default Excel path
    parser.add_argument(
        "--output",
        type=str,
        default="output/leads.xlsx",
        help="Path to output Excel file"
    )

    # Defining limit argument to control number of generated leads
    parser.add_argument(
        "--limit",
        type=int,
        default=50,
        help="Number of leads to generate"
    )

    # Parsing command-line arguments provided by the user
    args = parser.parse_args()

    # Calling main function with user-defined or default parameters
    main(args.input, args.output, args.limit)