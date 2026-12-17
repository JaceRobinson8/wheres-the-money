import pandas as pd

from pathlib import Path


def main():
    data_dir_root = Path("data/fiscal-data")
    OUTLAYS_FILE = data_dir_root / "MTS_OutlyAgcy_20261130_20261130.csv"
    RECEIPTS_FILE = data_dir_root / "MTS_RcptSrc_20261130_20261130.csv"
    df_outlays = pd.read_csv(OUTLAYS_FILE)
    df_receipts = pd.read_csv(RECEIPTS_FILE)
    print("** OUTLAYS **")
    print(df_outlays)

    print("** RECEIPTS **")
    print(df_receipts)


if __name__ == "__main__":
    main()
