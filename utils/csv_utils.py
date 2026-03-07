"""CSV utility functions."""

from pandas import DataFrame
from typing import List, Dict, Any


def get_preview(df: DataFrame, n: int = 10) -> DataFrame:
    return df.head(n)


def add_results_to_dataframe(
    df: DataFrame, results: List[Dict[str, Any]], response_column: str
) -> DataFrame:
    """Append processing results as new columns to the dataframe."""
    if not results:
        df[response_column] = ""
        return df

    responses = []
    for result in results:
        if result.get("success"):
            responses.append(result.get("response", ""))
        else:
            responses.append(f"ERROR: {result.get('error', 'Unknown error')}")

    if len(responses) != len(df):
        df = df.head(len(responses)).copy()

    df[response_column] = responses
    return df


def create_preview_with_results(
    df: DataFrame, results: List[Dict[str, Any]], response_column: str, n: int = 5
) -> DataFrame:
    """Create preview of first N rows with results appended."""
    if not results:
        return df.head(0).copy()

    results_subset = results[:n]
    preview = df.head(len(results_subset)).copy()
    return add_results_to_dataframe(preview, results_subset, response_column)


def calculate_summary(df: DataFrame, response_column: str) -> Dict[str, Any]:
    """Calculate processing summary statistics."""
    total = len(df)
    errors = df[response_column].str.startswith("ERROR:").sum()
    successes = total - errors

    return {
        "total_rows": total,
        "successful": successes,
        "failed": errors,
        "success_rate": (successes / total * 100) if total > 0 else 0,
    }


def dataframe_to_csv(df: DataFrame) -> bytes:
    return df.to_csv(index=False).encode("utf-8")
