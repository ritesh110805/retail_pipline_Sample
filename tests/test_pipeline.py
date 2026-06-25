from pathlib import Path

from src.retail_pipeline.pipeline import run_pipeline


def test_pipeline_runs_and_writes_outputs():
    result = run_pipeline()

    assert isinstance(result["transactions"], int)
    assert result["transactions"] > 0
    assert result["total_revenue"] >= 0
    assert result["top_city"]
    assert result["top_product"]

    output_dir = Path("outputs")
    assert (output_dir / "cleaned_sales.csv").exists()
    assert (output_dir / "merged_sales.csv").exists()
    assert (output_dir / "revenue_by_city.png").exists()
