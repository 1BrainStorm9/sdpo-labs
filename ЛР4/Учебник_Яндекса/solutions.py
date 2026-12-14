"""Solutions to the Yandex ML handbook tasks, chapter 2.2 "Linear models" (contest 60377).

Each class/function below is submitted to its own problem (A, B, C, F, G); the numeric
answers for D and E are produced by run_checks() on the Ames Iowa Housing data.
"""

import numpy as np
import pandas as pd
from typing import Optional, List

from sklearn.base import BaseEstimator, RegressorMixin, TransformerMixin
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.metrics import make_scorer, mean_absolute_error
from sklearn.model_selection import GridSearchCV, KFold, cross_val_score, train_test_split
from sklearn.pipeline import Pipeline, make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


# ---- A. Простая предобработка ---------------------------------------------------------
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


# ---- B. Логарифмическая метрика -------------------------------------------------------
def root_mean_squared_logarithmic_error(y_true, y_pred, a_min=1.0):
    y_true = np.asarray(y_true, dtype=float)
    y_pred = np.maximum(np.asarray(y_pred, dtype=float), a_min)
    if np.any(y_true < 0):
        raise ValueError("y_true contains negative values")
    return float(np.sqrt(np.mean((np.log(y_true) - np.log(y_pred)) ** 2)))


# ---- C. Экспоненциальная регрессия ----------------------------------------------------
class ExponentialLinearRegression(Ridge):
    """Ridge fitted on log(Y); predictions are brought back with exp."""

    def fit(self, X, Y, *args, **kwargs):
        return super().fit(X, np.log(Y), *args, **kwargs)

    def predict(self, X):
        return np.exp(super().predict(X))


# ---- F. Самописная линейная регрессия -------------------------------------------------
class SGDLinearRegressor(RegressorMixin, BaseEstimator):
    def __init__(self, lr=0.01, regularization=1., delta_converged=1e-2, max_steps=1000,
                 batch_size=64):
        self.lr = lr
        self.regularization = regularization
        self.max_steps = max_steps
        self.delta_converged = delta_converged
        self.batch_size = batch_size

        self.W = None
        self.b = None

    def fit(self, X, Y):
        X = np.asarray(X, dtype=float)
        Y = np.asarray(Y, dtype=float).reshape(-1)
        n_samples, n_features = X.shape
        rng = np.random.default_rng()
        self.W = np.zeros(n_features)
        self.b = float(Y.mean())
        batch_size = min(self.batch_size, n_samples)
        for _ in range(self.max_steps):
            batch = rng.choice(n_samples, size=batch_size, replace=False)
            features = X[batch]
            residual = features @ self.W + self.b - Y[batch]
            gradient = features.T @ residual / batch_size + self.regularization * self.W
            step_w = 2 * self.lr * gradient
            step_b = self.lr * 2 * residual.mean()
            self.W -= step_w
            self.b -= step_b
            if np.linalg.norm(step_w) < self.delta_converged:
                break
        return self

    def predict(self, X):
        return np.asarray(X, dtype=float) @ self.W + self.b


# ---- G. Пайплайн ---------------------------------------------------------------------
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


# ---- checks and answers for D and E -------------------------------------------------
def cross_validation_mae(data, seed=24, alpha=1.0):
    features = data.drop(columns="Sale_Price").select_dtypes(include="number")
    target = data["Sale_Price"].to_numpy()
    train, test = train_test_split(np.arange(len(data)), test_size=0.2, random_state=seed)
    combined = np.r_[train, test]
    cv = KFold(n_splits=5, shuffle=True, random_state=42)
    models = (LinearRegression(), ExponentialLinearRegression(alpha=alpha))
    return tuple(
        -cross_val_score(
            make_pipeline(StandardScaler(), model),
            features.iloc[combined],
            target[combined],
            cv=cv,
            scoring="neg_mean_absolute_error",
        ).mean()
        for model in models
    )


def run_checks(path="data.csv", seed=24):
    data = pd.read_csv(path)
    target = "Sale_Price"
    X_all = data.drop(columns=[target])
    y_all = np.array(data[target])
    data_train, data_test, Y_train, Y_test = train_test_split(
        X_all, y_all, test_size=0.2, random_state=seed)
    continuous = [c for c in X_all.columns if X_all[c].dtype in ("int64", "float64")]

    mae_lin, mae_exp = cross_validation_mae(data, seed=seed)
    print("D:", round(mae_lin), round(mae_exp))

    prep = BaseDataPreprocessor(continuous).fit(data_train)
    X_train = prep.transform(data_train)
    alphas = np.logspace(-3, 3, num=7, base=10.)
    gs = GridSearchCV(ExponentialLinearRegression(), {"alpha": alphas}, cv=5,
                      scoring=make_scorer(root_mean_squared_logarithmic_error,
                                          greater_is_better=False))
    gs.fit(X_train, Y_train)
    best = gs.best_params_["alpha"]
    print("E: alpha =", best, "-> answer", int(np.where(np.isclose(alphas, best))[0][0]) + 1)

    pipe = make_ultimate_pipeline().fit(data_train, Y_train)
    print("G: RMSLE test =", round(root_mean_squared_logarithmic_error(Y_test, pipe.predict(data_test)), 4))

    sgd = make_pipeline(BaseDataPreprocessor(continuous), SGDLinearRegressor())
    sgd.fit(data_train, Y_train)
    print("F: SGD MAE test =", round(mean_absolute_error(Y_test, sgd.predict(data_test))))
