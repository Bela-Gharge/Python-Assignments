import pandas as pd
from sklearn.datasets import load_wine
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import confusion_matrix,accuracy_score

def main():
    border = "-"*50

    print(border)
    print("Step 1 : Get Data")
    wine = load_wine()
    df = pd.DataFrame(wine.data , columns = wine.feature_names)
    df["Class"] = wine.target + 1
    print(df)
    print(border)

    print(border)
    print("Step 2 : Clean and Manipulate Data")
    print("Missing Values : ")
    print(df.isnull().sum())
    X = df.drop(columns=["Class"])
    Y = df["Class"]
    print(border)

    print(border)
    print("Step 3 : Train Data")
    X_train,X_test,Y_train,Y_test = train_test_split(X,Y,test_size=0.2,random_state=42)
    model = DecisionTreeClassifier(random_state=42,max_depth=3)
    model.fit(X_train,Y_train)
    print(border)

    print(border)
    print("Step 4 : Test Data")
    y_Pred = model.predict(X_test)
    print("Actual Values : ", list(Y_test))
    print("Predicted Values : ", list(y_Pred))
    print(border)

    print(border)
    print("Step 5 : Calculate Data")
    accuracy = accuracy_score(Y_test,y_Pred)
    print("Accuracy of Model : ",accuracy*100)
    print("Confusion Matrix : ")
    print(confusion_matrix(Y_test,y_Pred))
    print(border)

if __name__ == "__main__":
    main()