import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import norm

c = int(input("What number do you want it to be centered around : "))
v = int(input("By How Much do you want it to be centered around : "))

data = np.random.normal(loc=c, scale=v, size=1000)

indexes = np.arange(1, len(data)+1)
plt.scatter(indexes, data, alpha=0.6)
plt.xlabel("Index")
plt.ylabel("Value")
plt.title("Scatter Plot ")
plt.show()


plt.hist(data, bins=30, density=True, alpha=0.6, color="skyblue", edgecolor="black")
mu, sigma = np.mean(data), np.std(data)
xmin, xmax = plt.xlim()
x = np.linspace(xmin, xmax, 100)
pdf = norm.pdf(x, mu, sigma)

plt.plot(x, pdf, "r", linewidth=2)
plt.title("Normal Distribution (Bell Curve)")
plt.xlabel("Value")
plt.ylabel("Density")
plt.show()
