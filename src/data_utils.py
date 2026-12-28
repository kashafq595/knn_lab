from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler


def load_split(scale=True):
    """Return X_train, X_test, y_train, y_test."""
    X, y = load_breast_cancer(return_X_y=True)

    # 80% train, 20% test, same class ratio in both
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y)

    if scale:
        scaler = StandardScaler()
        X_train = scaler.fit_transform(X_train)  # learn from train only
        X_test = scaler.transform(X_test)        # apply the same scaling

    return X_train, X_test, y_train, y_test