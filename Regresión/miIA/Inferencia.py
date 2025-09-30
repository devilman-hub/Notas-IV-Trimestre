import tensorflow as tf
import numpy as np



modelo = tf.keras.models.load_model('RedNeuronal.keras')
def convertir(pulgadas):
    prediccion = modelo.predict(np.array([pulgadas]), verbose = 1)
    return prediccion[0][0]

entrada = float(input("Dame un Dato:\n"))
salida = convertir(entrada)
print(f"Resultado: {salida:.4f}metros")