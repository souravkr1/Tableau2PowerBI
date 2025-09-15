# Tableau to Power BI Migration Toolkit

This repository contains automation scripts to:
1. Extract Tableau metadata (connections + calculations) from TWB/TWBX files.
2. Translate Tableau calculations to Power Query (M) and DAX using AWS Glue + Bedrock.
3. Inject M Queries and DAX measures into Power BI datasets using Tabular Editor or Power BI REST API.

---

## Components
- `lambda_trigger.py`: Lambda function to trigger Glue job on Tableau file upload.
- `glue_extract.py`: Glue job script to extract Tableau metadata.
- `glue_translate.py`: Glue/Bedrock script to generate M Query + DAX stubs.
- `powerbi_inject.py`: Script to inject queries/measures into Power BI via REST API.

---

## Prerequisites
- AWS account with Glue, Lambda, Bedrock enabled.
- Azure AD Service Principal with Power BI API access.
- Python 3.9+
- Tabular Editor (optional alternative to REST API).

---

## Usage
1. Deploy Lambda + Glue jobs using provided scripts.
2. Upload Tableau workbook to S3 → triggers extraction + translation.
3. Run `powerbi_inject.py` to apply metadata to Power BI datasets.

