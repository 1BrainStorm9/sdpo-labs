import numpy as np
import pandas as pd
from typing import Optional, List
from sklearn.base import BaseEstimator, RegressorMixin, TransformerMixin
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import Ridge
from sklearn.pipeline import Pipeline, make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


def root_mean_squared_logarithmic_error(y_true, y_pred, a_min=1.0):
    y_true = np.asarray(y_true, dtype=float)
    y_pred = np.maximum(np.asarray(y_pred, dtype=float), a_min)
    if np.any(y_true < 0):
        raise ValueError("y_true contains negative values")
    return float(np.sqrt(np.mean((np.log(y_true) - np.log(y_pred)) ** 2)))
