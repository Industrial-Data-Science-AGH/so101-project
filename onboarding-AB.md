# Onboarding-AB

## System
```
Distributor ID:	Ubuntu
Description:	Ubuntu 24.04.5 LTS
Release:	24.04
Codename:	noble
Kernel: 7.0.0-44-generic
Python: 3.12.16 (środowisko uv)
GPU: NVIDIA GeForce RTX 4050 Laptop GPU
```

## lerobot-info
```
- LeRobot version: 0.7.0
- Platform: Linux-7.0.0-44-generic-x86_64-with-glibc2.39
- Python version: 3.12.16
- Huggingface Hub version: 2.6.0
- Transformers version: N/A
- Datasets version: N/A
- Numpy version: 2.2.6
- FFmpeg version: 6.1.1-3ubuntu5
- PyTorch version: 2.15.0+cu132
- Torchcodec version: N/A
- Is PyTorch built with CUDA support?: True
- Cuda version: 13.2
- GPU model: NVIDIA GeForce RTX 4050 Laptop GPU
- Using GPU in script?: <fill in>
- lerobot scripts: ['lerobot-annotate', 'lerobot-build-mp4-sidecar', 'lerobot-calibrate', 'lerobot-convert-dcp', 'lerobot-dataset-viz', 'lerobot-edit-dataset', 'lerobot-env-server', 'lerobot-eval', 'lerobot-find-cameras', 'lerobot-find-joint-limits', 'lerobot-find-port', 'lerobot-imgtransform-viz', 'lerobot-info', 'lerobot-policy-server', 'lerobot-record', 'lerobot-replay', 'lerobot-rollout', 'lerobot-setup-can', 'lerobot-setup-motors', 'lerobot-teleoperate', 'lerobot-train', 'lerobot-train-tokenizer']
```

## SO-101: obserwacja a akcja

Obserwacja w datasecie SO-101 to to, co robot odczytuje w danej chwili: aktualne pozycje sześciu przegubów ramienia (`observation.state`) oraz obrazy z dwóch kamer, z góry i z boku (`observation.images.up`, `observation.images.side`).
Akcja (`action`) to sześć docelowych pozycji tych samych przegubów, czyli polecenie, gdzie ramię ma się przesunąć w następnym kroku; podczas nagrywania danych wydawał je człowiek sterujący ramieniem leader.
