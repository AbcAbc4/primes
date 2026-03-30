import time
import os
import matplotlib
from PIL import Image
matplotlib.use('Agg')   # fuerza un backend compatible
import matplotlib.pyplot as plt
def primes(length):
	is_prime = [[True, n] for n in range(length + 1)]
  #now the get elimination
  for i in range(2, int(m.sqrt(length)) + 1):
    if is_prime[i][0] == False:
      continue
    for j in range(i ** 2, length + 1, i):
      is_prime[j][0] = False
  # pass form boolean to list
  primes = [y[1] for y in is_prime if y[0] == True and y[1] > 1]
  return primes

inputs = [500 * i for i in range(100)]
tiempos = []

for n in inputs:
    start = time.perf_counter()
    primes(n)
    end = time.perf_counter()
    tiempos.append(end - start)
print(tiempos)

plt.plot(inputs, tiempos, marker='o')
plt.xlabel("Tamaño del input")
plt.ylabel("Tiempo (s)")
plt.title("Tiempo de ejecución vs tamaño de input")
plt.grid(True)
plt.show()
