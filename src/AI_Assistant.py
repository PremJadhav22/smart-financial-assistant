from src.data_loader import load_data

df = load_data()

def ask_data(question):

    question = question.lower()

    if "average credit" in question:

        return f"""
Average Credit Amount:
{df['CreditAmount'].mean():.2f}
"""

    elif "total customers" in question:

        return f"""
Total Customers:
{len(df)}
"""

    elif "highest age group" in question:

        result = (
            df["AgeGroup"]
            .value_counts()
            .idxmax()
        )

        return result

    elif "maximum credit" in question:

        return str(
            df["CreditAmount"].max()
        )

    return """
Question not understood.

Examples:
- average credit
- total customers
- highest age group
- maximum credit
"""