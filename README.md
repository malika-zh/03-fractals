# Real-Time GPU Fractal Explorer 🚀
An interactive high-performance explorer for the Mandelbrot set, rendered entirely on the GPU using **Taichi Lang**. Designed for deep zooming at 60+ FPS with smooth cyber-punk color mapping.

![Preview](preview.gif)

## 🛠️ Technology Stack & Architecture
- **Language**: Python 3.x
- **Compute API**: **Taichi Lang** (High-Performance parallel computing on GPU via Vulkan/CUDA/Metal)
- **Rendering**: Taichi UI System for real-time visualization.

## ✨ Technical Highlights
- **GPU Acceleration**: Calculates millions of complex numbers in parallel per frame, achieving seamless real-time rendering (200+ FPS on modern GPUs).
- **Infinite Deep Zoom**: Implements arbitrary-precision floating-point arithmetic logic to explore near-infinite fractal depths.
- **Smooth Shading**: Utilizes continuous iteration count (normalized iteration count) to eliminate banding artifacts and create smooth color gradients.
- **Interactive Controls**: Real-time navigation via keyboard (pan and zoom).

## ⚙️ Quick Start
1. Install dependencies:
   ```bash
   pip install taichi numpy
Run the explorer:
python app.py
🎮 Controls
1. Zoom In/Out: Arrow Up / Arrow Down (or Mouse Scroll)
2. Pan: W, A, S, D (or Arrow Keys)