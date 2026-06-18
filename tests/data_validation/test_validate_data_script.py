"""Tests for validate_data.py CI validation helpers."""

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

import pandas as pd


MODULE_PATH = Path(__file__).resolve().parents[1] / "validate_data.py"
SPEC = spec_from_file_location("validate_data_script", MODULE_PATH)
validate_data_script = module_from_spec(SPEC)
SPEC.loader.exec_module(validate_data_script)


def test_check_data_types_accepts_pandas_string_dtype():
    """String extension dtypes should be accepted for categorical columns."""
    df = pd.DataFrame(
        {
            "CreditScore": [650, 700],
            "Geography": ["France", "Germany"],
            "Gender": ["Male", "Female"],
            "Age": [35, 42],
            "Tenure": [5, 7],
            "Balance": [10000.0, 20000.0],
            "NumOfProducts": [1, 2],
            "HasCrCard": [1, 0],
            "IsActiveMember": [1, 1],
            "EstimatedSalary": [50000.0, 60000.0],
            "Exited": [0, 1],
        }
    )
    df["Geography"] = df["Geography"].astype("string")
    df["Gender"] = df["Gender"].astype("string")

    assert validate_data_script.check_data_types(df) is True
