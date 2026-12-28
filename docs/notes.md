## Part 4
Maximum mean area is 2501, but maximum mean smoothness is only 0.1634.
I predict that mean area will affect the distance much more, because its values and differences are far larger. So scaling is needed.


## Part 6: predict()
- predictions = [] : an empty list to store the answers.
- for x in X : take one test sample at a time.
- distances : Euclidean distance from x to every training sample.
- np.argsort(...)[:k] : positions of the k closest samples.
- np.bincount : count how many neighbors belong to class 0 and class 1.
- votes.argmax() : the class with most votes; in a tie, the smaller label.
- return np.array : give all predictions as an array.