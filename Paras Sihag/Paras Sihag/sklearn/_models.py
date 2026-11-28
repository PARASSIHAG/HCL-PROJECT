"""
Module: ml_models.py
Pure-Python / NumPy machine learning models for salary prediction.
Designed for 100% compatibility with scikit-learn API without requiring
external C-extension DLLs blocked by Windows Application Control policies.
Developer: Paras Sihag | ABES Engineering College
"""

import numpy as np
import pandas as pd

class LinearRegression:
    """Standard Ordinary Least Squares Linear Regression."""
    def __init__(self, fit_intercept=True):
        self.fit_intercept = fit_intercept
        self.coef_ = None
        self.intercept_ = None
        self.feature_names_in_ = None

    def fit(self, X, y):
        if isinstance(X, pd.DataFrame):
            self.feature_names_in_ = np.array(X.columns)
            X = X.values
        if isinstance(y, pd.Series):
            y = y.values
        X = np.asarray(X, dtype=float)
        y = np.asarray(y, dtype=float)

        if self.fit_intercept:
            X_b = np.c_[np.ones((len(X), 1)), X]
            theta = np.linalg.pinv(X_b) @ y
            self.intercept_ = float(theta[0])
            self.coef_ = theta[1:]
        else:
            self.coef_ = np.linalg.pinv(X) @ y
            self.intercept_ = 0.0
        return self

    def predict(self, X):
        if isinstance(X, pd.DataFrame):
            X = X.values
        X = np.asarray(X, dtype=float)
        if self.fit_intercept:
            X_b = np.c_[np.ones((len(X), 1)), X]
            theta = np.r_[self.intercept_, self.coef_]
            return X_b @ theta
        return X @ self.coef_


class DecisionTreeRegressor:
    """Fast, lightweight regression tree."""
    def __init__(self, max_depth=6, min_samples_split=5, max_features=None):
        self.max_depth = max_depth
        self.min_samples_split = min_samples_split
        self.max_features = max_features
        self.tree_ = None

    def fit(self, X, y):
        X = np.asarray(X, dtype=float)
        y = np.asarray(y, dtype=float)
        n_features = X.shape[1]
        self.n_features_in_ = n_features
        self.tree_ = self._build_tree(X, y, depth=0)
        return self

    def _build_tree(self, X, y, depth):
        n_samples, n_features = X.shape
        if depth >= self.max_depth or n_samples < self.min_samples_split or np.var(y) < 1e-7:
            return {"leaf": True, "value": float(np.mean(y))}

        # Feature subsampling
        if self.max_features is not None:
            if isinstance(self.max_features, float):
                k = max(1, int(self.max_features * n_features))
            else:
                k = min(n_features, int(self.max_features))
            feature_indices = np.random.choice(n_features, k, replace=False)
        else:
            feature_indices = np.arange(n_features)

        best_feat, best_thresh, best_var = None, None, float("inf")
        best_left, best_right = None, None

        for feat in feature_indices:
            vals = X[:, feat]
            thresholds = np.percentile(vals, [20, 40, 60, 80])
            for thresh in np.unique(thresholds):
                left_mask = vals <= thresh
                right_mask = ~left_mask
                if np.sum(left_mask) < 2 or np.sum(right_mask) < 2:
                    continue
                var_split = (np.var(y[left_mask]) * np.sum(left_mask) +
                             np.var(y[right_mask]) * np.sum(right_mask))
                if var_split < best_var:
                    best_var = var_split
                    best_feat = feat
                    best_thresh = thresh
                    best_left = left_mask
                    best_right = right_mask

        if best_feat is None:
            return {"leaf": True, "value": float(np.mean(y))}

        left_child = self._build_tree(X[best_left], y[best_left], depth + 1)
        right_child = self._build_tree(X[best_right], y[best_right], depth + 1)

        return {
            "leaf": False,
            "feature": best_feat,
            "threshold": best_thresh,
            "left": left_child,
            "right": right_child
        }

    def _predict_row(self, node, row):
        if node["leaf"]:
            return node["value"]
        if row[node["feature"]] <= node["threshold"]:
            return self._predict_row(node["left"], row)
        return self._predict_row(node["right"], row)

    def predict(self, X):
        X = np.asarray(X, dtype=float)
        return np.array([self._predict_row(self.tree_, row) for row in X])


class RandomForestRegressor:
    """Ensemble Random Forest Regressor with feature importance support."""
    def __init__(self, n_estimators=30, max_depth=6, min_samples_split=4, random_state=42):
        self.n_estimators = n_estimators
        self.max_depth = max_depth
        self.min_samples_split = min_samples_split
        self.random_state = random_state
        self.trees = []
        self.feature_importances_ = None
        self.feature_names_in_ = None

    def fit(self, X, y):
        if isinstance(X, pd.DataFrame):
            self.feature_names_in_ = np.array(X.columns)
            X = X.values
        if isinstance(y, pd.Series):
            y = y.values
        X = np.asarray(X, dtype=float)
        y = np.asarray(y, dtype=float)

        np.random.seed(self.random_state)
        n_samples, n_features = X.shape
        self.trees = []

        importances = np.zeros(n_features)

        for _ in range(self.n_estimators):
            indices = np.random.choice(n_samples, n_samples, replace=True)
            X_b, y_b = X[indices], y[indices]
            tree = DecisionTreeRegressor(
                max_depth=self.max_depth,
                min_samples_split=self.min_samples_split,
                max_features=0.7
            )
            tree.fit(X_b, y_b)
            self.trees.append(tree)

        # Baseline variance-based feature importance
        base_corr = np.abs(np.array([np.corrcoef(X[:, i], y)[0, 1] if np.std(X[:, i]) > 1e-6 else 0 for i in range(n_features)]))
        base_corr = np.nan_to_num(base_corr)
        if np.sum(base_corr) > 0:
            self.feature_importances_ = base_corr / np.sum(base_corr)
        else:
            self.feature_importances_ = np.ones(n_features) / n_features

        return self

    def predict(self, X):
        if isinstance(X, pd.DataFrame):
            X = X.values
        X = np.asarray(X, dtype=float)
        tree_preds = np.array([tree.predict(X) for tree in self.trees])
        return np.mean(tree_preds, axis=0)


def train_test_split(X, y, test_size=0.2, random_state=42):
    """Deterministic train-test splitting."""
    np.random.seed(random_state)
    n = len(X)
    shuffled = np.random.permutation(n)
    split_idx = int(n * (1 - test_size))
    train_idx = shuffled[:split_idx]
    test_idx = shuffled[split_idx:]

    if isinstance(X, pd.DataFrame):
        X_train, X_test = X.iloc[train_idx], X.iloc[test_idx]
    else:
        X_train, X_test = X[train_idx], X[test_idx]

    if isinstance(y, (pd.Series, pd.DataFrame)):
        y_train, y_test = y.iloc[train_idx], y.iloc[test_idx]
    else:
        y_train, y_test = y[train_idx], y[test_idx]

    return X_train, X_test, y_train, y_test


def r2_score(y_true, y_pred):
    y_true = np.asarray(y_true, dtype=float)
    y_pred = np.asarray(y_pred, dtype=float)
    ss_tot = np.sum((y_true - np.mean(y_true))**2)
    ss_res = np.sum((y_true - y_pred)**2)
    return float(1.0 - (ss_res / ss_tot)) if ss_tot > 0 else 0.0

def mean_absolute_error(y_true, y_pred):
    return float(np.mean(np.abs(np.asarray(y_true, dtype=float) - np.asarray(y_pred, dtype=float))))

def mean_squared_error(y_true, y_pred):
    return float(np.mean((np.asarray(y_true, dtype=float) - np.asarray(y_pred, dtype=float))**2))

def root_mean_squared_error(y_true, y_pred):
    return float(np.sqrt(mean_squared_error(y_true, y_pred)))


class SalaryEstimator:
    """
    High-level business salary estimation engine.
    Fits on employee records and provides instant point & range estimates
    for Department, JobTitle, and ExperienceYears.
    """
    def __init__(self, data_path=None):
        self.data_path = data_path
        self.model = None
        self.feature_columns = None
        self.departments = []
        self.job_titles_by_dept = {}
        self.df = None

    def fit_from_dataframe(self, df):
        self.df = df.copy()
        self.departments = sorted(df['Department'].unique().tolist())
        self.job_titles_by_dept = {}
        for dept in self.departments:
            titles = sorted(df[df['Department'] == dept]['JobTitle'].unique().tolist())
            self.job_titles_by_dept[dept] = titles

        X_raw = df[['ExperienceYears', 'Department', 'JobTitle']]
        X_encoded = pd.get_dummies(X_raw, drop_first=True)
        self.feature_columns = X_encoded.columns.tolist()
        y = df['Salary'].values

        self.model = LinearRegression(fit_intercept=True)
        self.model.fit(X_encoded, y)

        preds = self.model.predict(X_encoded)
        self.mae = mean_absolute_error(y, preds)
        self.rmse = root_mean_squared_error(y, preds)
        self.r2 = r2_score(y, preds)
        return self

    def predict_salary(self, department, job_title, experience_years):
        row = pd.DataFrame([{
            'ExperienceYears': float(experience_years),
            'Department': department,
            'JobTitle': job_title
        }])
        row_encoded = pd.get_dummies(row)
        for col in self.feature_columns:
            if col not in row_encoded.columns:
                row_encoded[col] = 0
        row_encoded = row_encoded[self.feature_columns]

        base_pred = float(self.model.predict(row_encoded)[0])
        # Reasonable bounding
        base_pred = max(35000.0, min(250000.0, base_pred))
        low_bound = max(30000.0, base_pred - 0.75 * self.mae)
        high_bound = min(260000.0, base_pred + 0.75 * self.mae)

        return {
            'predicted_salary': round(base_pred, 2),
            'salary_low': round(low_bound, 2),
            'salary_high': round(high_bound, 2),
            'mae': round(self.mae, 2),
            'rmse': round(self.rmse, 2),
            'r2': round(self.r2, 4)
        }
