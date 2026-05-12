"""Run the complete bakery operations management analysis pipeline."""

from pathlib import Path
import subprocess
import sys


ROOT_DIR = Path(__file__).resolve().parents[1]
ANALYSIS_DIR = ROOT_DIR / "analysis"

SCRIPTS = [
    "01_prepare_data.py",
    "02_demand_analysis.py",
    "03_abc_analysis.py",
    "04_eoq_rop_analysis.py",
    "05_capacity_analysis.py",
    "06_forecasting.py",
    "07_recommendations.py",
]

IMPORTANT_OUTPUT_FILES = [
    "data/bakery_sales_raw.csv",
    "data/bakery_sales_cleaned.csv",
    "data/synthetic_operational_assumptions.csv",
    "outputs/raw_data_validation.txt",
    "outputs/raw_data_profile.csv",
    "outputs/raw_first_5_rows.csv",
    "outputs/raw_missing_values_by_column.csv",
    "outputs/data_quality_summary.csv",
    "outputs/daily_demand.csv",
    "outputs/hourly_demand.csv",
    "outputs/weekday_demand.csv",
    "outputs/item_demand.csv",
    "outputs/monthly_demand.csv",
    "outputs/period_of_day_demand.csv",
    "outputs/weekend_vs_weekday_demand.csv",
    "outputs/top_10_items.csv",
    "outputs/demand_summary.csv",
    "outputs/abc_classification.csv",
    "outputs/abc_summary_by_class.csv",
    "outputs/eoq_reorder_point.csv",
    "outputs/capacity_plan.csv",
    "outputs/capacity_summary.csv",
    "outputs/forecast_results.csv",
    "outputs/forecast_accuracy_summary.csv",
    "outputs/recommendation_matrix.csv",
    "outputs/implementation_plan.csv",
]


def run_script(script_name):
    script_path = ANALYSIS_DIR / script_name
    if not script_path.exists():
        raise FileNotFoundError(f"Required pipeline script not found: {script_path}")

    print(f"\n[{SCRIPTS.index(script_name) + 1}/{len(SCRIPTS)}] Running {script_name}...", flush=True)
    result = subprocess.run([sys.executable, str(script_path)], cwd=ROOT_DIR)
    if result.returncode != 0:
        raise RuntimeError(
            f"Pipeline stopped because {script_name} failed with exit code {result.returncode}. "
            "Check the error above, fix the affected input or script, and rerun python analysis/run_all.py."
        )


def main():
    print("Running bakery operations management analysis pipeline.", flush=True)

    try:
        for script_name in SCRIPTS:
            run_script(script_name)
    except Exception as exc:
        print(f"\nERROR: {exc}", file=sys.stderr, flush=True)
        sys.exit(1)

    generated_files = [ROOT_DIR / file_name for file_name in IMPORTANT_OUTPUT_FILES if (ROOT_DIR / file_name).exists()]
    chart_files = sorted((ROOT_DIR / "outputs" / "charts").glob("*.png"))

    print("\nPipeline completed successfully.")
    print("Important generated files:")
    for path in sorted(generated_files + chart_files):
        print(f"- {path.relative_to(ROOT_DIR)}")


if __name__ == "__main__":
    main()
