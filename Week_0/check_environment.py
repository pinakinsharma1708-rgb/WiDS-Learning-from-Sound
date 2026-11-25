"""
Environment check for the Learning-from-Sound project.

Run with your venv active:   python course/Week_0/check_environment.py
Save the output and put it in your Week 0 submission.
"""

import importlib
import os
import platform
import sys
import tempfile

REQUIRED = [
    "numpy", "scipy", "pandas", "matplotlib", "seaborn",
    "sklearn", "librosa", "soundfile", "jupyterlab", "tqdm",
    "torch", "torchaudio", "torchvision",
]
# torchaudio / torchvision are optional until Week 4, so we only warn about them.
OPTIONAL = {"torchaudio", "torchvision"}


def line(label, value):
    print(f"{label:<22} {value}")


def main():
    problems = []

    print("=" * 60)
    print("System")
    print("=" * 60)
    line("Python", sys.version.split()[0])
    line("Platform", platform.platform())
    in_venv = sys.prefix != getattr(sys, "base_prefix", sys.prefix)
    line("Inside a venv", "yes" if in_venv else "NO (activate your .venv)")
    if not in_venv:
        problems.append("not running inside a virtual environment")
    if sys.version_info < (3, 10):
        problems.append("Python 3.10 or newer is required")
    if "microsoft" in platform.release().lower():
        line("WSL", "yes")
        if os.getcwd().startswith("/mnt/"):
            problems.append("working under /mnt/...: move the project into your Linux home")

    print()
    print("=" * 60)
    print("Packages")
    print("=" * 60)
    for name in REQUIRED:
        try:
            mod = importlib.import_module(name)
            line(name, getattr(mod, "__version__", "installed"))
        except Exception as exc:  # noqa: BLE001
            tag = "warning" if name in OPTIONAL else "MISSING"
            line(name, f"{tag}: {type(exc).__name__}")
            if name not in OPTIONAL:
                problems.append(f"cannot import {name}")

    print()
    print("=" * 60)
    print("Functional checks")
    print("=" * 60)

    # 1. audio round trip
    try:
        import numpy as np
        import soundfile as sf

        fs = 16000
        t = np.arange(fs) / fs
        x = (0.5 * np.sin(2 * np.pi * 440 * t)).astype("float32")
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "tone.wav")
            sf.write(path, x, fs)
            y, fs2 = sf.read(path, dtype="float32")
        ok = fs2 == fs and y.shape == x.shape and float(np.max(np.abs(x - y))) < 1e-3
        line("WAV write/read", "ok" if ok else "FAILED")
        if not ok:
            problems.append("WAV round trip failed (try: sudo apt install libsndfile1)")
    except Exception as exc:  # noqa: BLE001
        line("WAV write/read", f"FAILED: {exc}")
        problems.append("soundfile not working")

    # 2. spectrogram
    try:
        import librosa

        S = librosa.feature.melspectrogram(y=x, sr=fs, n_fft=512, hop_length=160, n_mels=64)
        line("librosa log-mel", f"ok, shape {S.shape}")
    except Exception as exc:  # noqa: BLE001
        line("librosa log-mel", f"FAILED: {exc}")
        problems.append("librosa log-mel failed")

    # 3. plotting without a display
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt

        fig, ax = plt.subplots()
        ax.plot(x[:200])
        with tempfile.TemporaryDirectory() as d:
            fig.savefig(os.path.join(d, "t.png"))
        plt.close(fig)
        line("matplotlib savefig", "ok")
    except Exception as exc:  # noqa: BLE001
        line("matplotlib savefig", f"FAILED: {exc}")
        problems.append("matplotlib failed")

    # 4. torch
    try:
        import torch

        a = torch.randn(64, 64, requires_grad=True)
        (a @ a).sum().backward()
        line("torch autograd", "ok")
        line("CUDA available", str(torch.cuda.is_available()))
        mps = getattr(torch.backends, "mps", None)
        if mps is not None:
            line("MPS (Apple) avail.", str(mps.is_available()))
    except Exception as exc:  # noqa: BLE001
        line("torch autograd", f"FAILED: {exc}")
        problems.append("torch not working")

    # 5. data
    root = os.path.expanduser("~/wids/data")
    esc = os.path.isdir(os.path.join(root, "ESC-50", "audio"))
    sc = os.path.isdir(os.path.join(root, "speech_commands_v0.02"))
    line("~/wids/data/ESC-50", "found" if esc else "not yet (fine for Week 0)")
    line("~/wids/data/speech_cmds", "found" if sc else "not yet (fine for Week 0)")

    print()
    if problems:
        print("Problems found:")
        for p in problems:
            print("  -", p)
        sys.exit(1)
    print("Everything needed for Week 0 looks fine.")


if __name__ == "__main__":
    main()
