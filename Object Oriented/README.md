# Matplotlib Plotting Practice

This project contains basic practice and examples of **Matplotlib** for creating and customizing plots in Python.

## 📌 Overview

In this project, I practiced:

* Creating data using NumPy
* Using `np.linspace()` to generate evenly spaced values
* Creating mathematical data using NumPy
* Creating figures with Matplotlib
* Adding multiple axes to a figure using `add_axes()`
* Plotting data using `.plot()`
* Creating overlapping/inset plots
* Changing figure resolution using `dpi`
* Displaying plots using `plt.show()`

## 🛠️ Technologies Used

* Python
* NumPy
* Pandas
* Matplotlib

## 📂 Concepts Practiced

### 1. Creating Data with NumPy

```python
x = np.linspace(0, 5, 11)
y = x**2
```

`np.linspace()` generates 11 equally spaced values between 0 and 5.

### 2. Creating a Figure

```python
fig = plt.figure()
```

A Figure acts as the main container for the plots.

### 3. Adding Axes

```python
axis1 = fig.add_axes([0.1, 0.1, 0.8, 0.8])
```

`add_axes()` is used to manually position an axes inside the figure.

The values represent:

```text
[left, bottom, width, height]
```

### 4. Creating Multiple Axes

The project also demonstrates how to create multiple axes in the same figure and display an additional plot inside the main plot.

### 5. Changing Figure Resolution

```python
fig = plt.figure(dpi=200)
```

The `dpi` parameter increases the resolution of the generated figure.

## 📊 Example

The following mathematical relationship is plotted:

```text
y = x²
```

The project also includes a practice example with a smaller inset plot inside the main figure.

## 🎯 Learning Objective

The main purpose of this project is to understand the fundamentals of **Matplotlib figures, axes, positioning, and plotting** before moving on to more advanced data visualization techniques.

## ▶️ How to Run

Install the required libraries:

```bash
pip install numpy pandas matplotlib
```

Then run the Python file or execute the code in a Jupyter Notebook.

## 👨‍💻 Author

**Basharat Jutt**

This project was created as part of my Python and Machine Learning learning journey.
