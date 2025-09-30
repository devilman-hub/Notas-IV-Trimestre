import tensorflow as tf
import numpy as np
import json 
import pickle
from sklearn.preprocessing import LabelEncoder
from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Embedding, GlobalAveragePooling1D, Dropout
import matplotlib.pyplot as plt

#Paso #1 - Cargar y procesar los Datos.

with open('chatbot/dataset_carnet.json', 'r', encoding='utf-8') as file: 
    data = json.load(file)

#Generar vacíos.
patterns = []
labels = []

#Guardar Dataset.
for intent in data['intents']:
    tag = intent['tag']
    for pattern in intent['patterns']:
        patterns.append(pattern.lower())
        labels.append(tag)


#Paso #2 - Preprocesamiento de Texto -- Tokenización.

vocab_size = 1000
max_length = 20
tokenizer =  Tokenizer(num_words = 1000, oov_token = "<00V>")
tokenizer.fit_on_texts(patterns)
sequences = tokenizer.texts_to_sequences(patterns)
padded_sequences = pad_sequences(sequences, maxlen = max_length)

#Convertir Etiquetas a Números Enteros.
labels_encoder = LabelEncoder()
encoded_labels = labels_encoder.fit_transform(labels)
num_clases = len(labels_encoder.classes_)


#Paso #3 - Creación del Modelo - Proceso de vonertir palabras en vectores
model = Sequential([

    Embedding(vocab_size, 64, input_length = max_length),
    GlobalAveragePooling1D(),
    Dense(32, activation = 'relu'),
    Dropout(0.3),
    Dense(16, activation = 'relu'),
    Dense(num_clases, activation = 'softmax')
])

model.compile(

    optimizer = 'adam',
    loss = 'sparse_categorical_crossentropy',
    metrics = ['accuracy']
)

model.summary()

#Paso #4 - Entrenamiento.
history = model.fit(
    padded_sequences,
    encoded_labels,
    epochs = 100,
    validation_split = 0.2,
    verbose = 0.2,
    batch_size = 4
)

#Paso 5 - Evaluación.
train_accuracy = history.history['accuracy'][-1]
val_accuracy = history.history['val_accuracy'][-1]
print(f"Precisión de entrenamiento: {train_accuracy:.4f} ({train_accuracy*100:.2f}%)")
print(f"Precisión de validación: {val_accuracy:.4f} ({val_accuracy*100:.2f}%)")

#Paso #6 - Gráficas.
plt.figure(figsize = (12,4))
plt.plot(history.history['accuracy'], label = 'Entrenamiento')
plt.plot(history.history['val_accuracy'], label = 'Validación')
plt.title('Precisión del Modelo')
plt.xlabel('Epoca')
plt.ylabel('Perdida')
plt.legend()
plt.grid(True)
plt.show()


#Paso #7 - Guardado.

#Modelo.
model.save('chatbot.keras')

#Token - Wb: Escrito en Bit.
with open('tokenizer.picle', 'wb') as handle:
    pickle.dump(tokenizer, handle, protocol = pickle.HIGHEST_PROTOCOL)

#Encoder Labels.
with open('labels_encoders.pickle', 'wb') as handle:
    pickle.dump(labels_encoder, handle, protocol = pickle.HIGHEST_PROTOCOL)

#Respuestas Originales.
responses_dict = {}
for intent in data['intents']:
    responses_dict[intent['tag']] = intent['responses']


with open('responses.json', 'w', encoding = 'utf-8') as f:
    json.dump(responses_dict, f, ensure_ascii = False, indent = 2)


#Configuración.
config = {
    'vocab_size': vocab_size,
    'max_length': max_length,
    'num_classes': num_clases,
    'train_accuracy': train_accuracy,
    'val_accuracy ': val_accuracy,
    'classes': labels_encoder.classes_.tolist()
}

with open('model_config.json', 'w') as f:
    json.dump(config, f, indent = 2)


print(f"\n8. PRUEBAS RÁPIDAS DEL MODELO")
print("-" * 40)

def predecir_intencion(texto):
    sequence = tokenizer.texts_to_sequences([texto.lower()])
    padded = pad_sequences(sequence, maxlen=max_length, truncating='post')
    prediction = model.predict(padded, verbose=0)
    predicted_class = np.argmax(prediction[0])
    confidence = prediction[0][predicted_class]
    intent = labels_encoder.inverse_transform([predicted_class])[0]
    return intent, confidence

# Ejemplos de prueba
pruebas = [
    "¿Dónde puedo descargar mi carnet?",
    "Ni contraseña no funciona",
    "¿Cómo obtengo mi identificación?",
    "La clave del sistema académico está incorrecta"
]

for prueba in pruebas:
    intent, confidence = predecir_intencion(prueba)
    print(f"'{prueba}' → {intent} (confianza: {confidence:.3f})")
print(f"\n8. PRUEBAS RÁPIDAS DEL MODELO")
print("-" * 40)

def predecir_intencion(texto):
    sequence = tokenizer.texts_to_sequences([texto.lower()])
    padded = pad_sequences(sequence, maxlen=max_length, truncating='post')
    prediction = model.predict(padded, verbose=0)
    predicted_class = np.argmax(prediction[0])
    confidence = prediction[0][predicted_class]
    intent = labels_encoder.inverse_transform([predicted_class])[0]
    return intent, confidence

# Ejemplos de prueba
pruebas = [
    "¿dónde puedo descargar mi carnet?",
    "mi contraseña no funciona",
    "¿cómo obtengo mi identificación?",
    "la clave del sistema académico está incorrecta"
]

for prueba in pruebas:
    intent, confidence = predecir_intencion(prueba)
    print(f"'{prueba}' → {intent} (confianza: {confidence:.3f})")