import pytest
import numpy as np
from sklearn.linear_model import LogisticRegression
from ml.model import (
    train_model,
    inference,
    compute_model_metrics,
    save_model,
    load_model
)

# Sample dataset
X_train = np.array([[0], [1], [2], [3]])
y_train = np.array([0, 0, 1, 1])

X_test = np.array([[0.5], [2.5]])

# Instantiate model
model = train_model(X_train, y_train)


# TODO: implement the first test. Change the function name and input as needed
def test_model_algorithm():
    """
    Tests that training function returns a Logistic Regression model
    """
    assert isinstance(model, LogisticRegression)


# TODO: implement the second test. Change the function name and input as needed
def test_inference():
    """
    Tests that model produces a prediction for each test example and that all predictions are valid labels (0 or 1)
    """
    preds = inference(model, X_test)

    assert len(preds) == len(X_test)
    assert set(np.unique(preds)).issubset({0, 1})


# TODO: implement the third test. Change the function name and input as needed
def test_model_metrics():
    """
    Tests that the model evaluation function correctly calculates precision, recall, and F1 score
    """
    y = np.array([0, 1, 1, 0])
    preds = np.array([0, 1, 0, 0])
    
    p, r, fb = compute_model_metrics(y, preds)

    assert p == pytest.approx(1.0)
    assert r == pytest.approx(0.5)
    assert fb == pytest.approx(0.667, abs=0.001)
