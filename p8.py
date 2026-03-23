# Data Visualization

import matplotlib.pyplot as plt

# --- 1. Line Graph ---
x_line = [1, 2, 3, 4, 5]
y_line = [10, 20, 25, 30, 40]
plt.plot(x_line, y_line)
plt.title("Line Graph")
plt.xlabel("X Axis")
plt.ylabel("Y Axis")
plt.show()

# --- 2. Bar Chart ---
subjects = ["Maths", "Science", "English"]
marks = [85, 90, 75]
plt.bar(subjects, marks)
plt.title("Student Result")
plt.xlabel("Subjects")
plt.ylabel("Marks")
plt.show()

# --- 3. Pie Chart ---
labels = ["A", "B", "C", "D"]
sizes = [40, 30, 20, 10]
plt.pie(sizes, labels=labels, autopct="%1.1f%%")
plt.title("Pie Chart")
plt.show()

# --- 4. Histogram ---
data = [10, 20, 20, 30, 40, 40, 40, 50]
plt.hist(data, bins=5, edgecolor="black", linewidth=1.2)
plt.title("Histogram")
plt.xlabel("Values")
plt.ylabel("Frequency")
plt.show()

# --- 5. Scatter Plot ---
x_scat = [5, 7, 8, 7, 2, 17, 2]
y_scat = [99, 86, 87, 88, 100, 86, 103]
plt.scatter(x_scat, y_scat)
plt.title("Scatter Plot Example")
plt.xlabel("X Values")
plt.ylabel("Y Values")
plt.show()