"""Does training switch to the PyTorch for NVIDIA cards exactly when it should? uv run tests/gpu_torch_check.py"""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from training.gpu import restart_command  # noqa: E402

ARGV = ['training/retrain.py', '--name', 'colab']
SWITCH = ['uv', 'run', '--no-default-groups', '--group', 'training-gpu', 'python', *ARGV]

assert restart_command(ARGV, '2.8.0+cpu', True, 'linux') == SWITCH
assert restart_command(ARGV, '2.8.0+cpu', False, 'linux') is None, 'no card'
assert restart_command(ARGV, '2.8.0+cu128', True, 'linux') is None, 'already the right PyTorch'
assert restart_command(ARGV, '2.8.0+cpu', True, 'linux', already=True) is None, 'never twice'
assert restart_command(ARGV, '2.8.0', True, 'darwin') is None, 'Linux only'
print('5 checks passed')
