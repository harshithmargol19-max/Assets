import pandas as pd


data = pd.read_csv("trainingdata.csv")

print("Output:")
print(data)


attributes = data.iloc[:, :-1]
target = data.iloc[:, -1]


print("\nThe target is:")
print(target.values.tolist())


h = ['0'] * len(attributes.columns)

print("\nInitial Hypothesis:", h)


for i in range(len(data)):

    
    if target.iloc[i] == "Yes":

        for j in range(len(attributes.columns)):

        
            if h[j] == '0':
                h[j] = attributes.iloc[i, j]

           
            elif h[j] != attributes.iloc[i, j]:
                h[j] = '?'

        print("\nUpdated Hypothesis:", h)


print("\nThe final specific hypothesis is:", h)