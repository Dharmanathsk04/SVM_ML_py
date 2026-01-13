from sklearn.svm import SVC
x = [[0,0],[1,1],[1,0],[0,1]]
y = [0,1,1,0]

print(SVC().fit(x, y).predict([[1,0]]))