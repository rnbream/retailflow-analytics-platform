from retailflow.transformation.silver_pipeline import (run_silver_pipeline,)


if __name__ == "__main__":
    silver_data = run_silver_pipeline(
        source_path="data/bronze/retail_transactions.csv",
        output_path="data/silver/retail_transactions_silver.csv",
    )

    print("\nRETAILFLOW PIPELINE REPORT")
    print("=========================")

    print(f"Total transactions: {len(silver_data)}")
    print(f"Total columns: {len(silver_data.columns)}")

    print(
        f"Total sales: PHP "
        f"{silver_data['sales_amount'].sum():,.2f}"
    )

    print("\nFirst five records:")
    print(silver_data.head())
