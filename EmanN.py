import numpy as np
np.random.seed(42)
i1, i2 = 0.05, 0.10
w1, w2, w3, w4, w5, w6, w7, w8 = np.random.uniform(-0.5, 0.5, 8)
b1, b2 = 0.5, 0.7
h1 = np.tanh(i1 * w1 + i2 * w2 + b1)
h2 = np.tanh(i1 * w3 + i2 * w4 + b1)
o1 = np.tanh(h1 * w5 + h2 * w6 + b2)
o2 = np.tanh(h1 * w7 + h2 * w8 + b2)

print(o1, o2)