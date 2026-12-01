# K-MEANS CLUSTERING

from sklearn.cluster import KMeans
import numpy as np
import matplotlib.pyplot as plt

x1 = np.array([3, 1, 1, 2, 1, 6, 6, 6, 5, 6,
               7, 8, 9, 8, 9, 9, 9, 8])

x2 = np.array([5, 4, 6, 6, 5, 8, 6, 7, 7, 7,
               1, 2, 1, 2, 3, 2, 3, 3])


X = np.array(list(zip(x1, x2)))



plt.scatter(x1, x2)
plt.xlim(0, 10)
plt.ylim(0, 10)
plt.xlabel("X1")
plt.ylabel("X2")
plt.title("Dataset")
plt.show()




k = 3

kmeans = KMeans(n_clusters=k, random_state=0, n_init=10)
kmeans.fit(X)


labels = kmeans.labels_


centroids = kmeans.cluster_centers_

print("Cluster Labels:")
print(labels)

print("\nCluster Centroids:")
print(centroids)

print("\nPoint -> Cluster")

for i in range(len(X)):
    print("Point", X[i], "-> Cluster", labels[i] + 1)

colors = ['r', 'b', 'g']
markers = ['s', 'o', '^']

plt.figure()

for i in range(k):
    
    points = X[labels == i]
    
    plt.scatter(points[:, 0],
                points[:, 1],
                color=colors[i],
                marker=markers[i],
                label="Cluster " + str(i + 1))

plt.scatter(centroids[:, 0],
            centroids[:, 1],
            color='black',
            marker='X',
            s=150,
            label="Centroids")

plt.xlim(0, 10)
plt.ylim(0, 10)

plt.xlabel("X1")
plt.ylabel("X2")
plt.title("K-Means Clustering")

plt.legend()
plt.show()