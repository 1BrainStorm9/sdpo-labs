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
