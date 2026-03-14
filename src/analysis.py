import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("student_dataset.csv")
print(data)

data["Average"] = data[["Math","Science","English"]].mean(axis=1)
print("\nData with Average:")
print(data)

topper = data.loc[data["Average"].idxmax()]
print("\nTopper of the class:")
print(topper)

data.plot(x="Name", y=["Math","Science","English"], kind ="bar")


plt.title("student Marks Analysis")
plt.xlabel("students")
plt.ylabel("Marks")
plt.savefig("student_chart.png")

plt.show()