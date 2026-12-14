"""Calculate the two rounded cross-validation MAEs for the Ames Housing data."""

from argparse import ArgumentParser

import pandas as pd

from solutions import cross_validation_mae


SOURCE = "https://raw.githubusercontent.com/estnafinema0/Housing-Price-Analysis/main/data/data.csv"


def main() -> None:
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("csv", nargs="?", default=SOURCE, help="Ames Housing CSV path or URL")
    parser.add_argument("--alpha", type=float, default=1.0, help="Exponential model L2 penalty")
    args = parser.parse_args()
    data = pd.read_csv(args.csv)
    print(*(round(mae) for mae in cross_validation_mae(data, alpha=args.alpha)))


if __name__ == "__main__":
    main()
