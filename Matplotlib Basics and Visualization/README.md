# Matplotlib Basics & Data Visualization

This project is a beginner-level practice project for learning **Matplotlib** and basic data visualization in Python.

The project demonstrates how to create simple plots, customize graphs with titles and axis labels, and work with subplots.

## 📌 Topics Covered

* Creating data using NumPy
* Using `np.linspace()`
* Performing mathematical operations on arrays
* Creating line plots with Matplotlib
* Adding plot titles
* Adding X-axis and Y-axis labels
* Creating multiple subplots
* Introduction to the Object-Oriented approach in Matplotlib

## 🛠️ Libraries Used

* **NumPy** – For creating and manipulating numerical data
* **Matplotlib** – For creating graphs and visualizations
* **Pandas** – Imported for practice and future data-handling tasks

## 📊 What the Code Does

### 1. Creating Data

NumPy's `linspace()` function is used to generate evenly spaced values:

```python
x = np.linspace(0, 5, 11)
y = x**2
```

Here, `x` contains 11 equally spaced values between `0` and `5`, while `y` contains the square of each `x` value.

### 2. Creating a Line Plot

The project creates a basic line plot using:

```python
plt.plot(x, y)
```

The graph is then customized using:

```python
plt.title("Hello")
plt.xlabel("x-axis")
plt.ylabel("y-axis")
```

### 3. Subplots

The project also demonstrates how to create multiple plotting areas in a single figure using:

```python
plt.subplot(2, 2, 1)
plt.subplot(2, 2, 2)
plt.subplot(2, 2, 3)
plt.subplot(2, 2, 4)
```

This creates a **2 × 2 grid** containing four subplot positions.

### 4. Practice

A second example is included with a different range of values:

```python
x = np.linspace(1, 5, 11)
y = x**2

plt.plot(x, y)
plt.show()
```

This helps reinforce the basic concept of creating and displaying mathematical data through graphs.

## 🎯 Learning Objectives

By completing this project, I practiced:

* Understanding NumPy arrays
* Generating evenly spaced numerical data
* Creating basic visualizations
* Understanding the `plot()` function
* Customizing graphs
* Understanding the concept of subplots
* Getting started with Matplotlib's Object-Oriented approach

## 🚀 Future Improvements

* Add different types of plots such as bar charts and scatter plots
* Add legends and grid lines
* Practice multiple datasets on the same graph
* Learn Matplotlib's Object-Oriented API in more detail
* Create visualizations using real-world datasets

## 👨‍💻 Author

**Basharat Jutt**

This project is part of my Python and Machine Learning learning journey.
