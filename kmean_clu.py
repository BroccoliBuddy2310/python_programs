# K-Means Clustering

from sklearn.cluster import KMeans
import numpy as np
import matplotlib.pyplot as plt

data = np.array([[1,2], [1,4], [1,0], [10,2], [10,4], [10,0]])

kmeans = KMeans(n_clusters=2, random_state=0)
kmeans.fit(data)

labels = kmeans.labels_
centroids = kmeans.cluster_centers_

plt.scatter(data[:,0], data[:,1], c=labels, cmap='viridis', s=100)

plt.scatter(centroids[:,0], centroids[:,1], 
            c='red', marker='X', s=300, label='Centroids')

plt.title("K-Means Clustering Visualization")
plt.xlabel("Feature 1")
plt.ylabel("Feature 2")
plt.legend()
plt.show()