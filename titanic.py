"""
Hello from LivePreso :) This is the file you should be editing. Good luck!
"""
import pandas as pd
path = "./titanic.csv"


def number_of_passengers():
    df = pd.read_csv(path)
    return len(df)


def total_fare_paid():
    df = pd.read_csv(path)
    return df['Fare'].sum()

def median_fare():
    df = pd.read_csv(path)
    return df['Fare'].median()


def cherbourg_survival_rate():
    df = pd.read_csv(path)
    cherbourg = df[df['Embarked'] == 'C']
    return cherbourg['Survived'].mean()


def passenger_class_by_survival():
    df = pd.read_csv(path)
    survival_by_class = df.groupby('Pclass')['Survived'].mean().sort_values(ascending=False)
    return list(survival_by_class.index)