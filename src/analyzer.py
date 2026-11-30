
import pandas as pd
from pathlib import Path

# Project directories
BASE_DIR = Path(__file__).resolve().parent.parent
DATASET_PATH = BASE_DIR / "dataset" / "devsecops_pipeline_security_dataset.xlsx"
REPORT_DIR = BASE_DIR / "reports"

REPORT_DIR.mkdir(exist_ok=True)

def analyze_security():

    print("\n================================")
    print(" DEVSECOPS SECURITY ANALYZER")
    print("================================")

    # Read Excel dataset
    df = pd.read_excel(DATASET_PATH)

    print("\nTotal Records:", len(df))

    # Vulnerability severity analysis
    print("\n--- Vulnerability Severity ---")

    severity = df["Vulnerability_Severity"].value_counts()

    for level, count in severity.items():
        print(f"{level}: {count}")

    # Public exposure analysis
    print("\n--- Infrastructure Exposure ---")

    exposure = df["Public_Exposure"].value_counts()

    for status, count in exposure.items():
        print(f"{status}: {count}")

    # Pipeline stage analysis
    print("\n--- CI/CD Pipeline Stages ---")

    stages = df["CI_CD_Pipeline_Stage"].value_counts()

    for stage, count in stages.items():
        print(f"{stage}: {count}")

    # Generate report
    report_path = REPORT_DIR / "security_report.txt"

    with open(report_path, "w", encoding="utf-8") as file:

        file.write("DEVSECOPS SECURITY ANALYSIS REPORT\n")
        file.write("==================================\n\n")

        file.write(f"Total Records: {len(df)}\n\n")

        file.write("Vulnerability Severity:\n")
        file.write(severity.to_string())
        file.write("\n\nInfrastructure Exposure:\n")
        file.write(exposure.to_string())
        file.write("\n\nCI/CD Pipeline Stages:\n")
        file.write(stages.to_string())

    print("\nSecurity report generated successfully!")
    print("Report Location:", report_path)


if __name__ == "__main__":
    analyze_security()
