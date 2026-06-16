import pandas as pd
from pathlib import Path

def load_data():

    data_path = Path(__file__).resolve().parent.parent / "data" / "german_credit_data.csv"
    df = pd.read_csv(data_path)

    df.drop_duplicates(inplace=True)

    # Normalize column names and rename to canonical names
    df.columns = df.columns.str.strip()
    df.rename(
        columns={
            "Credit amount": "CreditAmount",
            "Saving accounts": "SavingAccounts",
            "Checking account": "CheckingAccount",
        },
        inplace=True,
    )

    if "CreditAmount" not in df.columns:
        raise ValueError(
            f"Missing required column 'CreditAmount' after normalization. Available columns: {df.columns.tolist()}"
        )

    if "Age" not in df.columns:
        raise ValueError(
            f"Missing required column 'Age'. Available columns: {df.columns.tolist()}"
        )
    
    # Create AgeGroup if not already present
    if "AgeGroup" not in df.columns:
        df["AgeGroup"] = pd.cut(
            df["Age"],
            bins=[18,30,45,60,100],
            labels=["18-30","31-45","46-60","60+"],
        )
    
    # Create Risk column (dummy classification for demo)
    if "Risk" not in df.columns:
        df["Risk"] = df["CreditAmount"].apply(
            lambda x: "bad" if x > df["CreditAmount"].quantile(0.75) else "good"
        )

    return df