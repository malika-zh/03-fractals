import matplotlib.pyplot as plt
import numpy as np



def create_mandelbrot(xmin, xmax, ymin, ymax, width, height, max_iter):
 
  r1 = np.linspace(xmin, xmax, width)
  r2 = np.linspace(ymin, ymax, height)
  c = r1 + r2[:, None] * 1j

  z = np.zeros(c.shape, dtype=complex)
  output = np.zeros(c.shape, dtype=int)

 
  for i in range(max_iter):
    
    not_diverged = np.abs(z) <= 2.0
    z[not_diverged] = z[not_diverged] ** 2 + c[not_diverged]
    output[not_diverged] = i

  return output




width, height = 1000, 1000

max_iter = 256


image = create_mandelbrot(-2.0, 0.5, -1.25, 1.25, width, height, max_iter)


fig = plt.figure(figsize=(8, 8))

plt.imshow(image, extent=[-2.0, 0.5, -1.25, 1.25], cmap='inferno')
plt.colorbar(label='Iteration count')
plt.title('Mandelbrot Set Fractal')
plt.xlabel('Real Axis (X)')
plt.ylabel('Imaginary Axis (Y)')


plt.show()