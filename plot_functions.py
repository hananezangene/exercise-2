import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-5, 5, 500)

y1 = x**3
y2 = np.cos(1.2 * x)
y3 = np.exp(-(x**2))

plt.figure(figsize=(8, 6))
plt.plot(x, y1, 'purple', linestyle='--', linewidth=2)
plt.title('Plot of y = x^3')
plt.xlabel('x')
plt.ylabel('y')
plt.grid(True)
plt.show()

plt.figure(figsize=(8, 6))
plt.plot(x, y2, 'green', linestyle='--', linewidth=2, label='cos(1.2x)')
plt.plot(x, y3, 'red', linestyle='-', linewidth=2, label='exp(-x^2)')
plt.title('Plot of y = cos(1.2x) and y = exp(-x^2)')
plt.xlabel('x')
plt.ylabel('y')
plt.grid(True)
plt.legend()
plt.show()

plt.figure(figsize=(8, 6))
plt.plot(x, y1, 'pink', linestyle='--', linewidth=2)
plt.fill_between(x, y1, 0, color='lightblue', alpha=0.3)
plt.title('Plot of y = x^3 with Filled Area')
plt.xlabel('x')
plt.ylabel('y')
plt.grid(True)
plt.show()