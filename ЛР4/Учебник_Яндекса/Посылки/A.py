import numpy as np
import pandas as pd
from typing import Optional, List
from sklearn.base import BaseEstimator, RegressorMixin, TransformerMixin
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import Ridge
from sklearn.pipeline import Pipeline, make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


class BaseDataPreprocessor(TransformerMixin):
    def __init__(self, needed_columns: Optional[List[str]] = None):
        self.needed_columns = needed_columns
        self.scaler = StandardScaler()

    def _select(self, data: pd.DataFrame) -> pd.DataFrame:
        return data if self.needed_columns is None else data[self.needed_columns]

    def fit(self, data, *args):
        self.scaler.fit(self._select(data))
        return self

    def transform(self, data: pd.DataFrame) -> np.ndarray:
        return np.asarray(self.scaler.transform(self._select(data)))
