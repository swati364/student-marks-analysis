import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv('student_data.csv')
print(data)

data.plot(x="Name", y=["Math", "Science", "English"], kind="bar")
plt.show()
