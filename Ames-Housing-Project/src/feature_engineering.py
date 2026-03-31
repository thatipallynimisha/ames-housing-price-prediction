import matplotlib.pyplot as plt
import numpy as np

# Dummy data (replace later with real model results)
y_true = np.random.rand(100)
y_pred = np.random.rand(100)

# Residual Plot
plt.scatter(y_true, y_pred)
plt.xlabel("Actual")
plt.ylabel("Predicted")
plt.title("Residual Plot")
plt.savefig("outputs/residual_plots.png")
plt.close()

# Feature Importance (dummy)
features = ["Area", "Bedrooms", "Bathrooms"]
importance = [0.5, 0.3, 0.2]

plt.bar(features, importance)
plt.title("Feature Importance")
plt.savefig("outputs/feature_importance.png")
plt.close()