# HIERARCHICAL CLUSTERING

import pandas as pd
import matplotlib.pyplot as plt

from scipy.cluster.hierarchy import dendrogram, linkage
from sklearn.cluster import AgglomerativeClustering


data = pd.read_csv("Mall_Customers.csv")


X = data.iloc[:, [-2, -1]].values



Z = linkage(X, method='ward')

plt.figure(figsize=(10, 5))
dendrogram(Z)

plt.title("Dendrogram")
plt.xlabel("Customers")
plt.ylabel("Euclidean Distance")
plt.show()




k = 5

model = AgglomerativeClustering(
    n_clusters=k,
    metric='euclidean',
    linkage='ward'
)

labels = model.fit_predict(X)



result = data[['CustomerID']].copy()

result['Annual Income'] = X[:, 0]
result['Spending Score'] = X[:, 1]
result['Cluster'] = labels + 1

print("\nCustomers with Cluster:")
print(result.head(20).to_string(index=False))




plt.figure(figsize=(8, 6))

for i in range(k):
    points = X[labels == i]

    plt.scatter(
        points[:, 0],
        points[:, 1],
        label="Cluster " + str(i + 1)
    )

plt.title("Clusters of Customers")
plt.xlabel("Annual Income")
plt.ylabel("Spending Score")
plt.legend()
plt.show()