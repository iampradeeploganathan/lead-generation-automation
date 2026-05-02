# Lead Generation Automation
## Overview

This project implements a Python-based automation workflow that converts unstructured NGO directory data into a structured lead dataset suitable for outreach and analysis. The script ingests a publicly available dataset containing organization names and reference links, transforms it into a standardized lead format, enriches the data by generating contact emails from domain information, and enhances geographic context through external API integration. The final output is exported as a clean Excel file that can be directly used by business or operations teams.

## Industry Relevance

In real-world scenarios, organizations involved in partnerships, fundraising, social impact analysis, or B2B outreach often rely on fragmented and inconsistent data sources such as NGO directories, public registries, or scraped listings. This project mirrors that exact situation by taking semi-structured input data and converting it into a usable lead database. The email generation logic simulates a common industry practice where contact details are inferred from known domains when direct contact data is unavailable. The integration of a public country information API demonstrates how external data sources are used in production systems to enrich datasets and improve contextual understanding without manual intervention.

This workflow can be directly applied in roles such as data analyst, business analyst, or data engineer, where the responsibility includes preparing lead datasets for marketing campaigns, partnership pipelines, or CRM systems. The output format aligns with how data is typically consumed in Excel-based workflows across operations teams, making the result immediately actionable.

## Approach

The system is designed as a modular data pipeline that separates each stage of processing to ensure clarity and maintainability. It begins by validating and loading the dataset, ensuring that required fields such as organization name and link are present. The data is then transformed into a standardized schema with clearly defined columns for name, website, location, and email. Email addresses are generated programmatically by extracting domain names from URLs, which reflects a practical approach used when explicit contact details are missing.

The project incorporates an external API call to enrich the location field with additional geographic metadata, including region and capital information. This demonstrates how external services can be integrated into data pipelines to improve data quality and usability. The dataset is then cleaned by removing duplicates and handling missing values to ensure consistency. Finally, the processed data is limited to a configurable number of records and exported to an Excel file in a structured format.

## Execution

The script is executed through a command-line interface, allowing the user to specify input and output paths as well as the number of leads to generate. This makes the solution reusable and adaptable to different datasets without requiring code changes. The automation runs end-to-end, from raw data ingestion to final output generation, without manual intervention.

## Outcome

The result of this project is a structured lead dataset containing organization names, generated email addresses, website links, and enriched location information. The output is designed to be directly usable in operational workflows such as outreach campaigns, partnership identification, or reporting. The implementation demonstrates how a simple but well-structured automation pipeline can significantly reduce manual effort in preparing lead data and improve the reliability of downstream processes.
