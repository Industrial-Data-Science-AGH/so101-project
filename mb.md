# Onboarding – MB

- **Główny System operacyjny:** Linux
- **Dystrybucja:** Fedora 44
- **Wersja Pythona:** 3.12.16

*Pozostałe systemy:*
- *Ubuntu 24.04.5.1*
- *Windows 11*
## Wynik "lerobot-info"
```text
- LeRobot version: 0.6.1
- Platform: Linux-7.3.8-200.fc44.x86_64-x86_64-with-glibc2.43
- Python version: 3.12.16
- Huggingface Hub version: 1.33.0
- Transformers version: 5.5.4
- Datasets version: 4.8.5
- Numpy version: 2.2.6
- FFmpeg version: 8.1.4
- PyTorch version: 2.11.0+cu128
- Torchcodec version: 0.11.1+cpu
- Is PyTorch built with CUDA support?: True
- Cuda version: 12.8
- GPU model: NVIDIA GeForce RTX 3060 Ti
- Using GPU in script?: <fill in>
- lerobot scripts: ['lerobot-annotate', 'lerobot-calibrate', 'lerobot-dataset-viz',
 'lerobot-edit-dataset', 'lerobot-eval', 'lerobot-find-cameras', 'lerobot-find-joint-limits',
 'lerobot-find-port', 'lerobot-imgtransform-viz', 'lerobot-info', 'lerobot-record',
 'lerobot-replay', 'lerobot-rollout', 'lerobot-setup-can', 'lerobot-setup-motors',
 'lerobot-teleoperate', 'lerobot-train', 'lerobot-train-tokenizer']
```
## Dataset SO-101 – obserwacja i akcja

W datasecie SO-101 obserwacja to aktualny stan robota i otoczenia. W skrócie to jest to 
co model widzi i w jakiej pozycji znajduje się robot. Znajdują się tam informacje o 
aktualnym ułożeniu (kątach) serw oraz informacje o aktualnej klatce wideo z kamer. 
Natomiast akcja to komenda wysyłana do robota, określająca jego docelową pozycję (ułożenie serw) w jaką ma się ustawić.
