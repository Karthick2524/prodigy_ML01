# Import necessary libraries
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from tkinter import *
from tkinter import messagebox

# Load the dataset
df = pd.read_csv("train.csv")

# Select features and target
df = df[["GrLivArea", "BedroomAbvGr", "FullBath", "SalePrice"]]
df = df.dropna()

X = df[["GrLivArea", "BedroomAbvGr", "FullBath"]]  # Features
y = df["SalePrice"]  # Target

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train model
model = LinearRegression()
model.fit(X_train, y_train)

# GUI using Tkinter
def predict_price():
    try:
        area = float(entry_area.get())
        bedrooms = int(entry_bedroom.get())
        bathrooms = int(entry_bathroom.get())
        prediction = model.predict([[area, bedrooms, bathrooms]])
        messagebox.showinfo("Prediction", f"Estimated House Price: ${int(prediction[0]):,}")
    except:
        messagebox.showerror("Error", "Invalid input. Please enter numbers only.")

# Build GUI
root = Tk()
root.title("House Price Predictor")

Label(root, text="Square Footage (GrLivArea):").grid(row=0, column=0)
entry_area = Entry(root)
entry_area.grid(row=0, column=1)

Label(root, text="Number of Bedrooms:").grid(row=1, column=0)
entry_bedroom = Entry(root)
entry_bedroom.grid(row=1, column=1)

Label(root, text="Number of Bathrooms:").grid(row=2, column=0)
entry_bathroom = Entry(root)
entry_bathroom.grid(row=2, column=1)

Button(root, text="Predict Price", command=predict_price).grid(row=3, columnspan=2, pady=10)

root.mainloop()
