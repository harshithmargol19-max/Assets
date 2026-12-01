import pandas as pd


data = pd.read_csv("data.csv")


X = data.iloc[:, :-1].values
Y = data.iloc[:, -1].values

print("The attributes are:")
print(X.tolist())

print("The target is:")
print(Y.tolist())


S = ['0'] * len(X[0])
G = [['?'] * len(X[0])]

print("\nInitialization of specific_h and general_h")
print("Specific hypothesis:", S)
print("Generic hypothesis:", G)


for i in range(len(X)):

    x = X[i]

    print("\nInstance", i + 1, "is", x.tolist())

    
    if Y[i] == "Yes":

        print("Instance is Positive")

       
        for j in range(len(S)):
            if S[j] == '0':
                S[j] = x[j]
            elif S[j] != x[j]:
                S[j] = '?'

        
        G = [g for g in G
             if all(g[j] == '?' or g[j] == x[j] for j in range(len(x)))]

       
        G = [g for g in G
             if all(g[j] == '?' or g[j] == S[j]
                    for j in range(len(x)) if S[j] != '?')]

    else:

        print("Instance is Negative")

        new_G = []

        for g in G:

           
            if not all(g[j] == '?' or g[j] == x[j]
                       for j in range(len(x))):
                new_G.append(g)

           
            else:
                for j in range(len(x)):

                    if g[j] == '?' and S[j] != '?':

                        h = g.copy()
                        h[j] = S[j]

                       
                        if h[j] != x[j]:
                            new_G.append(h)

        G = new_G

    print("Specific hypothesis after", i + 1, "Instance:", S)
    print("Generic hypothesis after", i + 1, "Instance:", G)

print("\nFinal Specific_h:")
print(S)

print("\nFinal General_h:")
print(G)