import numpy as np
from sklearn.base import BaseEstimator, RegressorMixin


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
