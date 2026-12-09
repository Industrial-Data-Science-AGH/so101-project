# Onboarding-OJ

# lerobot-info
- LeRobot version: 0.7.1
- Platform: Linux-7.0.0-44-generic-x86_64-with-glibc2.39
- Python version: 3.12.3
- Huggingface Hub version: 2.6.0
- Transformers version: N/A
- Datasets version: 5.2.0
- Numpy version: 2.5.4
- FFmpeg version: 6.1.1-3ubuntu5
- PyTorch version: 2.15.0+cpu
- Torchcodec version: 0.17.0+cpu
- Is PyTorch built with CUDA support?: False
- Cuda version: N/A
- GPU model: N/A
- Using GPU in script?: No (CPU only)
- lerobot scripts: ['lerobot-annotate', 'lerobot-build-mp4-sidecar', 'lerobot-calibrate', 'lerobot-convert-dcp', 'lerobot-dataset-viz', 'lerobot-edit-dataset', 'lerobot-env-server', 'lerobot-eval', 'lerobot-find-cameras', 'lerobot-find-joint-limits', 'lerobot-find-port', 'lerobot-imgtransform-viz', 'lerobot-info', 'lerobot-policy-server', 'lerobot-record', 'lerobot-replay', 'lerobot-rollout', 'lerobot-score', 'lerobot-setup-can', 'lerobot-setup-motors', 'lerobot-teleoperate', 'lerobot-train', 'lerobot-train-tokenizer']

# system
Distributor ID:	Ubuntu
Description:	Ubuntu 24.04.5 LTS
Release:	24.04
Codename:	noble
kernel:  7.0.0-44-generic
Python 3.12.3


# so-101: obserwacja a akcja:
Obserwacja jest to aktualna pozycja samego robota (observation.state) oraz obraz jego otoczenia (observation.images), które robot sam sczytuje w czasie rzeczywistym na podstawie wbudowanych czujników, sensorów i kamer. Jest to pozycja absolutna opisująca stan tu i teraz.  
  
akcja to docelowa pozycja tego samego robota w następnych momentach ruchu, nadawana mu przez sterowanie (model uczenia maszynowego lub człowieka za pomocą kontrolera). W tym datasecie również jest to pozycja absolutna, a nie wartość względna względem obecnej obserwacji.

