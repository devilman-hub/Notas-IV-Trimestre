import tensorflow as tf
import numpy as np
import matplotlib.pyplot as plt

#Dataset.

entrada = np.array([1, 6, 30, 7, 70, 43, 503, 201, 1005, 99], dtype = float)
salida = entrada * 0.0254

#Red Neuronal.

#Cómo entrenar el modelo - Optimizar - Tasa de Aprendizaje (sino aprende bien, se cambia la Tasa), Error cuadrático numérico y la métrica sirve para evaluar el rendimiento del modelo. MAE = Error Absoluto de Medición.

modelo = tf.keras.Sequential([tf.keras.layers.Dense(units = 1, input_shape = [1], name = 'capa_conversion')])
modelo.compile(optimizer = tf.keras.optimizers.Adam(learning_rate = 0.01), loss = 'mean_squared_error', metrics = ['mae'])


#Keras hace Neuronas.
#Layer = Capa.
#Dense = Densidad: Cuantas neuronas puede tener.
#Adam = Modelo Optimizado.
#Mean_Squared_Error: Error cuadrático.

#capa1 = tf.keras.layers.Dense(units = 1, input_shape = [1])
#modelo = tf.keras.Sequential([capa1])
#modelo.compile(optimizer = tf.keras.optimizers.Adam(0.1), loss = 'mean_squared_error')

#Entrenamiento.

#Datos de Entrada - Resultado - Épocas (Números de Ciclos para Entrenamiento) - Todos los Datos de entrada se separe en 0.2 los Datos de Entrada, en este caso un 20% - Verbose: Salida de la Consola. 
#Fit: Entrene.
#Más Épocas más Datos de Entrada.

entrenamiento = modelo.fit(entrada, salida, epochs = 980, validation_split = 0.2, verbose = 1)
print("Entrenando")


#Validación.
#Abs = Valor Absoluto.

datosP = np.array([16, 22, 53])
predicciones = modelo.predict(datosP, verbose = 1)
valoresR = datosP*0.0254
print('Validaciones: ')
for i in range(len(datosP)):
    error = abs(predicciones[i][0]-valoresR[i]/ valoresR[i]*100)
    print(f"{datosP[i]:3.0f} pulg->Pred:{predicciones[i][0]:.4f} / Real: {valoresR[i]:.4f} & Errores: {error:.2f}")


#Guardado.

modelo.save('RedNeuronal.keras') #Se guarda la Neurona.
modelo.save_weights('pesos.weights.h5')


#Observar el comportamiento del Modelo.
plt.xlabel("Epochs")
plt.ylabel("Errors")
plt.plot(entrenamiento.history["loss"])
plt.show()

print("Fin del Entrenamiento")


#Paso de Datos.

#Inferencia.
#i = input("Ingrese su valor: ")
#i = float(i)


#predicción = modelo.predict(np.array([i]))
#print("El valor es: ", str(predicción))

