from src.retail_pipeline.pipeline import run_pipeline


if __name__ == "__main__":
    result = run_pipeline()
    print("Pipeline completed successfully")
    print(result)
