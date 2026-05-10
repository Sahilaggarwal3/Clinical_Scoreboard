import pandas as pd
import json
import re


def clean_column(col_tuple):
    """
    Convert multi-index column into clean metric name
    """
    parts = [str(c).strip() for c in col_tuple if c and str(c) != "nan"]

    col = " ".join(parts)


    col = re.sub(r"Unnamed: \d+_level_\d+", "", col)


    col = re.sub(r"\s+", " ", col).strip()

    return col


def make_unique(columns):
    seen = {}
    new_cols = []

    for col in columns:
        if col not in seen:
            seen[col] = 0
            new_cols.append(col)
        else:
            seen[col] += 1
            new_cols.append(f"{col}_{seen[col]}")

    return new_cols


def is_metadata_row(value):
    return str(value).strip() in ["Focus:", "Source:", "Role:"]


def convert_excel_to_json(input_file, output_file):
    df = pd.read_excel(input_file, header=[0, 1])


    cleaned_cols = [clean_column(col) for col in df.columns]
    df.columns = make_unique(cleaned_cols)


    df = df.dropna(axis=1, how="all")


    first_col = df.columns[0]
    df = df.rename(columns={first_col: "label"})

    metadata = {}

    for _, row in df.iterrows():
        label = str(row["label"]).strip()

        if label.startswith("Focus"):
            for col in df.columns[1:]:
                if pd.notna(row[col]):
                    metadata.setdefault(col, {})["focus"] = row[col]

        elif label.startswith("Source"):
            for col in df.columns[1:]:
                if pd.notna(row[col]):
                    metadata.setdefault(col, {})["source"] = row[col]

        elif label.startswith("Role"):
            for col in df.columns[1:]:
                if pd.notna(row[col]):
                    metadata.setdefault(col, {})["role"] = row[col]

   
    data_rows = []

    for _, row in df.iterrows():
        label = row["label"]


        if is_metadata_row(label):
            continue


        try:
            date = pd.to_datetime(label).date().isoformat()
        except:
            continue  

        for col in df.columns[1:]:
            value = row[col]

            if pd.isna(value):
                continue

       
            if isinstance(value, pd.Timestamp):
                value = value.isoformat()

            data_rows.append({
                "date": date,
                "metric": col,
                "value": value
            })

    result = {
        "metadata": metadata,
        "data": data_rows
    }

    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2, ensure_ascii=False)

    print("JSON saved to {}".format(output_file))


if __name__ == "__main__":
    convert_excel_to_json("Scoreboard Test.xlsx", "output.json")
