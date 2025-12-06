import pytest 
import pickle 
import numpy as np
import os
import sys

# Obter caminhos absolutos
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
API_PATH = os.path.join(BASE_DIR, "Api")
MODEL_PATH = os.path.join(BASE_DIR, "Model", "random_forest_iris.pkl")
MODEL_PATH_LEGACY = os.path.join(BASE_DIR, "Model", "Model", "random_forest_iris.pkl")

sys.path.insert(0, API_PATH)
from app import app

# Carregando o modelo - tentar primeiro o caminho padrão, depois o legado
if os.path.exists(MODEL_PATH):
    model_file = MODEL_PATH
elif os.path.exists(MODEL_PATH_LEGACY):
    model_file = MODEL_PATH_LEGACY
else:
    raise FileNotFoundError(f"Model not found at {MODEL_PATH} or {MODEL_PATH_LEGACY}")

with open(model_file, "rb") as f:
    model = pickle.load(f)
print(f"✓ Test model loaded from: {model_file}")

def teste_predicao():
    input_data = np.array([5.1, 3.5, 1.4, 0.2])
    prediction = model.predict([input_data])
    assert prediction[0] == 0  # Classe esperada para a entrada fornecida
    assert isinstance(prediction[0], np.integer) # Verifica se a saída é um inteiro numpy

def teste_api_predict():
    tester = app.test_client()
    response = tester.post('/predict', data=dict(
        sepal_length=5.1,
        sepal_width=3.5,
        petal_length=1.4,
        petal_width=0.2
    ), follow_redirects=True)
    assert response.status_code == 200
    # Verifica se o nome da classe está na resposta (ao invés do índice)
    assert b'Predicted class: Setosa' in response.data
    assert b'Class Index: 0' in response.data  # Verifica também o índice