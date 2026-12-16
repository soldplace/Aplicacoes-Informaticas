import numpy as np
import matplotlib.pyplot as plt

plt.style.use("default")

x = np.linspace(0, 2*np.pi, 200)
y1 = np.sin(x)
y2 = np.cos(x)

plt.plot(x, y1, color="red", label="função sin(x)")
plt.plot(x, y2, color="blue", label="função cos(x)")
plt.xlabel("x")
plt.ylabel("f(x)")
plt.title("Gráficos de duas funções trigonometricas")
plt.grid(True)
plt.legend()
plt.show()
