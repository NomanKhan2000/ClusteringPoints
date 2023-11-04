from numpy import array
from pandas import read_csv
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
import pickle

n_clusters = 4

# Importing points from pickle
with open("points.pickle", "rb") as pl:
    points = array(pickle.load(pl))

# # Importing points from csv
# with open("points.csv", "r") as csvfile:
#     next(csvfile)   # Ignore Header
#     points = array([[float(item) for item in row[:-1].split(",")] for row in csvfile])

print(points)

# Applying CLustering. Change this to use other clustering algorithms
kmeans = KMeans(n_clusters=n_clusters)
kmeans.fit(points)
plt.scatter(*points.T, c=kmeans.labels_)
plt.show()