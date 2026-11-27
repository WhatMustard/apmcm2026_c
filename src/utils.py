from pathlib import Path
import pandas as pd

def load_and_check(file_path: Path) -> pd.DataFrame:
    df = pd.read_csv(file_path)

    print(f"===数据体检：{file_path} ===")
    print(f"样本数：{df.shape[0]}行，特征数：{df.shape[1]}列\n")

    if "CallType" in df.columns:
        print("【CallType】样本分布")
        print(df["CallType"].value_counts(dropna=False),"\n")

    print("【各列数据类型和缺失值数量】")
    summary = pd.DataFrame({
        "dtype": df.dtypes,
        "missing": df.isna().sum(),
    })
    print(summary, "\n")

    print("【前三行预览】")
    print(df.head(3))
    return df


if __name__ == "__main__":
    project_root = Path(__file__).resolve().parent.parent
    data01_path = project_root / "data" / "Data01_AfricanPenguins_seasurface_calls_acoustics.csv"
    df_calls = load_and_check(data01_path)