import numpy as np
import pandas as pd
from typing import Optional, List
from sklearn.base import BaseEstimator, RegressorMixin, TransformerMixin
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import Ridge
from sklearn.pipeline import Pipeline, make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


class ExponentialLinearRegression(Ridge):
    """Ridge fitted on log(Y); predictions are brought back with exp."""

    def fit(self, X, Y, *args, **kwargs):
        return super().fit(X, np.log(Y), *args, **kwargs)

    def predict(self, X):
        return np.exp(super().predict(X))


class OneHotPreprocessor(TransformerMixin, BaseEstimator):
    """Scaled numeric columns plus one-hot encoded categorical columns."""

    def __init__(self, numeric=None, categorical=None):
        self.numeric = numeric
        self.categorical = categorical

    def fit(self, data, *args):
        num = self.numeric if self.numeric is not None else [
            c for c in data.columns if data[c].dtype.kind in "if"]
        cat = self.categorical if self.categorical is not None else [
            c for c in data.columns if data[c].dtype == object]
        self.ct_ = ColumnTransformer([
            ("num", make_pipeline(SimpleImputer(strategy="median"), StandardScaler()), num),
            ("cat", OneHotEncoder(handle_unknown="ignore"), cat),
        ])
        self.ct_.fit(data)
        return self

    def transform(self, data):
        out = self.ct_.transform(data)
        return out.toarray() if hasattr(out, "toarray") else np.asarray(out)


def make_ultimate_pipeline():
    return Pipeline([
        ("prep", OneHotPreprocessor()),
        ("model", ExponentialLinearRegression(alpha=10.0)),
    ])
