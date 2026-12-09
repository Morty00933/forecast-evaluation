import numpy as np

from forecast_evaluation import breakdown, compare, evaluate

x = np.random.default_rng(1).poisson(50, (100, 156))
y = x[:, 104:]
baseline = x[:, 52:104]
p = np.tile(x[:, 91:104].mean(1, keepdims=True), (1, 52))
print(evaluate(y, p))
print([part["fa"] for part in breakdown(y, p)])
print(compare(y, p, baseline))
