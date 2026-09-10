import sys
import taichi as ti
from mandelbrot_gpu import FractalRenderer


def main():
  width, height = 800, 800
  renderer = FractalRenderer(width, height)

  window = ti.ui.Window('GPU Real-Time Fractal Explorer', (width, height))
  canvas = window.get_canvas()

  max_iter = 250

  print('Fractal Explorer Initialized. Use GUI window to explore.')

  while window.running:
    
    if window.is_pressed(ti.ui.UP):
      renderer.zoom[None] *= 1.05
    if window.is_pressed(ti.ui.DOWN):
      renderer.zoom[None] /= 1.05

    
    move_speed = 0.05 / renderer.zoom[None]
    if window.is_pressed('a') or window.is_pressed(ti.ui.LEFT):
      renderer.center_x[None] -= move_speed
    if window.is_pressed('d') or window.is_pressed(ti.ui.RIGHT):
      renderer.center_x[None] += move_speed
    if window.is_pressed('w'):
      renderer.center_y[None] += move_speed
    if window.is_pressed('s'):
      renderer.center_y[None] -= move_speed

    
    renderer.render(max_iter)

    
    canvas.set_image(renderer.pixels)
    window.show()


if __name__ == '__main__':
  main()