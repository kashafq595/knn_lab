from src.knn_scratch import KNNScratch

# Two clearly separated groups
X = [[0, 0], [0, 1], [5, 5], [5, 6]]
y = [0, 0, 1, 1]


def test_two_clear_groups():
    model = KNNScratch(k=1).fit(X, y)
    assert model.predict([[0, 0.4], [5, 5.4]]).tolist() == [0, 1]


def test_majority_vote():
    model = KNNScratch(k=3).fit(X, y)
    assert model.predict([[0, 0]]).tolist() == [0]