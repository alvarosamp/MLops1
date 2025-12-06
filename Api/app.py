import pickle
import os
from flask import Flask, request, render_template

# Obter o caminho absoluto do diretório do modelo e templates
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATES_DIR = os.path.join(BASE_DIR, "Templates")

# Criar Flask app com diretório de templates correto
app = Flask(__name__, template_folder=TEMPLATES_DIR)
# Tentar primeiro o caminho padrão, depois o caminho aninhado (legado)
MODEL_PATH = os.path.join(BASE_DIR, "Model", "random_forest_iris.pkl")
MODEL_PATH_LEGACY = os.path.join(BASE_DIR, "Model", "Model", "random_forest_iris.pkl")

def load_model():
    # Verificar qual caminho existe
    if os.path.exists(MODEL_PATH):
        model_file = MODEL_PATH
    elif os.path.exists(MODEL_PATH_LEGACY):
        model_file = MODEL_PATH_LEGACY
    else:
        raise FileNotFoundError(f"Model file not found. Tried: {MODEL_PATH} and {MODEL_PATH_LEGACY}")
    
    with open(model_file, "rb") as f:
        model = pickle.load(f)
    print(f"✓ Model loaded from: {model_file}")
    return model

model = load_model()

# Mapeamento das classes do Iris
IRIS_CLASSES = {
    0: 'Setosa',
    1: 'Versicolor',
    2: 'Virginica'
}

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    features = [float(x) for x in request.form.values()]
    prediction = model.predict([features])
    predicted_class = int(prediction[0])
    class_name = IRIS_CLASSES.get(predicted_class, f'Unknown ({predicted_class})')
    
    # Retornar o nome da classe ao invés do índice
    return render_template('index.html', 
                         prediction_text=f'Predicted class: {class_name}',
                         class_index=predicted_class)

if __name__ == "__main__":
    app.run(debug=True)

