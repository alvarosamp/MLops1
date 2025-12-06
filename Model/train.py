import pickle
import os
import json
import numpy as np
from datetime import datetime
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)

# Configurações
RANDOM_STATE = 42
TEST_SIZE = 0.2
N_ESTIMATORS = 100
CV_FOLDS = 5

# Carregar dados
iris_data = load_iris()
X, y = iris_data.data, iris_data.target

# Dividir dados
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=TEST_SIZE,
    random_state=RANDOM_STATE,
    stratify=y  # Mantém proporção das classes
)

print(f"Training set size: {len(X_train)}")
print(f"Test set size: {len(X_test)}")
print(f"Class distribution in training: {dict(zip(*np.unique(y_train, return_counts=True)))}")

# Treinar modelo
model = RandomForestClassifier(
    n_estimators=N_ESTIMATORS,
    random_state=RANDOM_STATE,
    max_depth=5,  # Limita profundidade para evitar overfitting
    min_samples_split=5,
    min_samples_leaf=2
)
model.fit(X_train, y_train)

# Predições
y_pred = model.predict(X_test)

# Validação cruzada no conjunto de treino
cv_scores = cross_val_score(model, X_train, y_train, cv=CV_FOLDS)
print(f"\n=== Cross-Validation Results ===")
print(f"CV Scores: {cv_scores}")
print(f"CV Mean: {cv_scores.mean():.4f} (+/- {cv_scores.std() * 2:.4f})")

# Métricas no conjunto de teste
accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred, average='weighted')
recall = recall_score(y_test, y_pred, average='weighted')
f1 = f1_score(y_test, y_pred, average='weighted')

print(f"\n=== Test Set Performance ===")
print(f"Accuracy: {accuracy * 100:.2f}%")
print(f"Precision: {precision * 100:.2f}%")
print(f"Recall: {recall * 100:.2f}%")
print(f"F1-Score: {f1 * 100:.2f}%")

# Matriz de confusão
conf_matrix = confusion_matrix(y_test, y_pred)
print(f"\n=== Confusion Matrix ===")
print(conf_matrix)

# Relatório de classificação
print(f"\n=== Classification Report ===")
print(classification_report(y_test, y_pred, target_names=iris_data.target_names))

# Importância das features
feature_importance = dict(zip(iris_data.feature_names, model.feature_importances_))
print(f"\n=== Feature Importance ===")
for feature, importance in sorted(feature_importance.items(), key=lambda x: x[1], reverse=True):
    print(f"{feature}: {importance:.4f}")

# Salvar modelo
model_path = os.path.join(os.path.dirname(__file__), "random_forest_iris.pkl")
os.makedirs(os.path.dirname(model_path), exist_ok=True)
with open(model_path, "wb") as f:
    pickle.dump(model, f)
print(f"\n✓ Model saved to {model_path}")

# Salvar métricas para MLOps
metrics = {
    "timestamp": datetime.now().isoformat(),
    "model_type": "RandomForestClassifier",
    "hyperparameters": {
        "n_estimators": N_ESTIMATORS,
        "max_depth": 5,
        "min_samples_split": 5,
        "min_samples_leaf": 2,
        "random_state": RANDOM_STATE
    },
    "dataset": {
        "total_samples": len(X),
        "train_size": len(X_train),
        "test_size": len(X_test),
        "n_features": X.shape[1],
        "n_classes": len(np.unique(y))
    },
    "cross_validation": {
        "cv_folds": CV_FOLDS,
        "cv_scores": cv_scores.tolist(),
        "cv_mean": float(cv_scores.mean()),
        "cv_std": float(cv_scores.std())
    },
    "test_performance": {
        "accuracy": float(accuracy),
        "precision": float(precision),
        "recall": float(recall),
        "f1_score": float(f1)
    },
    "confusion_matrix": conf_matrix.tolist(),
    "feature_importance": feature_importance
}

metrics_path = os.path.join(os.path.dirname(model_path), "metrics.json")
with open(metrics_path, "w") as f:
    json.dump(metrics, f, indent=2)
print(f"✓ Metrics saved to {metrics_path}")
