import taichi as ti

ti.init(arch=ti.gpu)


@ti.data_oriented
class FractalRenderer:

  def __init__(self, width: int = 800, height: int = 800):
    self.width = width
    self.height = height
    self.pixels = ti.field(dtype=ti.math.vec3, shape=(width, height))

    self.zoom = ti.field(dtype=float, shape=())
    self.center_x = ti.field(dtype=float, shape=())
    self.center_y = ti.field(dtype=float, shape=())

    self.zoom[None] = 1.0
    self.center_x[None] = -0.75
    self.center_y[None] = 0.0

  @ti.kernel
  def render(self, max_iter: int):
    for i, j in self.pixels:
      x = (
          (i - self.width / 2) / (0.5 * self.zoom[None] * self.width)
          + self.center_x[None]
      )
      y = (
          (j - self.height / 2) / (0.5 * self.zoom[None] * self.height)
          + self.center_y[None]
      )

      c_real = x
      c_imag = y
      z_real = 0.0
      z_imag = 0.0

      n = 0
      while n < max_iter and (z_real * z_real + z_imag * z_imag) < 4.0:
        z_temp = z_real * z_real - z_imag * z_imag + c_real
        z_imag = 2.0 * z_real * z_imag + c_imag
        z_real = z_temp
        n += 1

      if n == max_iter:
        self.pixels[i, j] = ti.math.vec3(0.0, 0.0, 0.0)
      else:
        hue = 0.1 + 1.2 * (n / max_iter)
        r = ti.sin(hue * 6.0 + 0.0) * 0.5 + 0.5
        g = ti.sin(hue * 6.0 + 2.0) * 0.5 + 0.5
        b = ti.sin(hue * 6.0 + 4.0) * 0.5 + 0.5
        self.pixels[i, j] = ti.math.vec3(r, g, b)