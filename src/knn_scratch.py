import numpy as np


class KNNScratch:
    def __init__(self, k=5):
        self.k = k  # number of neighbors that vote

    def fit(self, X, y):
        # KNN training only stores the data
        self.X = np.asarray(X)
        self.y = np.asarray(y)
        return self

    def predict(self, X):
        predictions = []
        for x in np.asarray(X):
            # Euclidean distance from x to every training sample
            distances = np.sqrt(((self.X - x) ** 2).sum(axis=1))
            # indices of the k closest samples
            nearest = np.argsort(distances, kind="stable")[:self.k]
            # count the votes for each class
            votes = np.bincount(self.y[nearest])
            predictions.append(votes.argmax())  # tie: smaller label
        return np.array(predictions)