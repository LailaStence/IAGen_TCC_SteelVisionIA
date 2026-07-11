import tensorflow as tf
from tensorflow.keras import layers, models

# 1. Cria uma estrutura simples de modelo
model = models.Sequential([
    layers.Dense(10, activation='relu', input_shape=(32,)),
    layers.Dense(1)
])

# 2. Compila o modelo
model.compile(optimizer='adam', loss='mse')

# 3. Esta linha cria o arquivo físico .keras no seu computador
model.save('meu_modelo.keras')
print("Arquivo .keras gerado com sucesso!")

