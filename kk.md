# LeRobot-info output:
- LeRobot version: 0.7.1
- Platform: Linux-7.3.6-arch1-2-x86_64-with-glibc2.44
- Python version: 3.12.16
- Huggingface Hub version: 1.33.0
- Transformers version: 5.22.2
- Datasets version: 5.2.0
- Numpy version: 2.2.6
- FFmpeg version: n9.1
- PyTorch version: 2.15.0+cu132
- Torchcodec version: 0.17.0+cpu
- Is PyTorch built with CUDA support?: False
- Cuda version: N/A
- GPU model: N/A
- Using GPU in script?: <fill in>
- lerobot scripts: ['lerobot-annotate', 'lerobot-build-mp4-sidecar', 'lerobot-calibrate', 'lerobot-convert-dcp', 'lerobot-dataset-viz', 'lerobot-edit-dataset', 'lerobot-env-server', 'lerobot-eval', 'lerobot-find-cameras', 'lerobot-find-joint-limits', 'lerobot-find-port', 'lerobot-imgtransform-viz', 'lerobot-info', 'lerobot-policy-server', 'lerobot-record', 'lerobot-replay', 'lerobot-rollout', 'lerobot-score', 'lerobot-setup-can', 'lerobot-setup-motors', 'lerobot-teleoperate', 'lerobot-train', 'lerobot-train-tokenizer']

# Info
System: Arch Linux
Python: wklejam to co jest po uv python list
cpython-3.14.10-linux-x86_64-gnu                  /usr/bin/python3.14
cpython-3.14.10-linux-x86_64-gnu                  /usr/bin/python3 -> python3.14
cpython-3.14.10-linux-x86_64-gnu                  /usr/bin/python -> python3
cpython-3.12.16-linux-x86_64-gnu                  .local/bin/python3.12 -> .local/share/uv/python/cpython-3.12-linux-x86_64-gnu/bin/python3.12
cpython-3.12.16-linux-x86_64-gnu                  .local/share/uv/python/cpython-3.12-linux-x86_64-gnu/bin/python3.12
cpython-3.11.18-linux-x86_64-gnu                  <download available>
cpython-3.10.22-linux-x86_64-gnu                  .local/share/uv/python/cpython-3.10-linux-x86_64-gnu/bin/python3.10

# Akcja, obserwacja
Generalnie w tym datasecie obserwacje to obraz z tych dwóch kamer oraz te położenia przedstawiane na
wykresach czyli observation.state. Akcja to docelowe położenie tych przegubów + ee.
