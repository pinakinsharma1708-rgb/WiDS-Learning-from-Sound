# Week 0: Getting set up

**Budget:** 6 to 8 hours, spread over the days before Week 1. No machine learning this week.
**Goal:** by the end you have a working Linux-style shell, a Python environment you can recreate,
a GitHub fork you can push to, and enough NumPy and Matplotlib to start treating sound as an array.

Most of what goes wrong later in a project like this is not machine learning. It is a broken
environment, a Git history nobody can read, or a loop that should have been one line of NumPy.
This week removes those.

---

## 1. Your operating system

Everything in this project assumes a Unix-style shell. You do **not** need to wipe your laptop.

| You have | What to do |
|---|---|
| **Linux** (Ubuntu 22.04 or 24.04 preferred) | Nothing. You are set. |
| **Windows 10/11** | Install **WSL2** with an Ubuntu distribution and work inside it. Do not dual-boot for this. |
| **macOS** | Use the built-in Terminal. Install [Homebrew](https://brew.sh/) and then `brew install git python`. |

Native Windows (PowerShell, Anaconda Prompt) can work, but we will not be able to debug it for you.

### If you are on Windows

1. Install WSL following Microsoft's guide: https://learn.microsoft.com/en-us/windows/wsl/install
   (one command, `wsl --install`, in an administrator PowerShell, then a restart).
2. Open "Ubuntu" from the Start menu and create your Linux username and password.
3. **Keep all your project files inside the Linux filesystem** (`/home/<you>/...`), not under `/mnt/c/...`.
   Reading thousands of small audio files across that boundary is painfully slow, and file permissions behave oddly.
4. Edit code from VS Code using the WSL extension: https://code.visualstudio.com/docs/remote/wsl
   Run `code .` from inside your WSL project folder.

### First commands to know

```
pwd            # where am I
ls -lh         # what is here, with sizes
cd, mkdir      # move, make folders
cp, mv, rm     # copy, move, delete (rm has no recycle bin)
cat, less      # look inside a file
grep, find     # search contents, search names
du -sh *       # how big is everything here
```

Install the basics (Ubuntu / WSL):

```
sudo apt update
sudo apt install git build-essential python3 python3-venv python3-pip libsndfile1
```

---

## 2. Python environment

Use a virtual environment per project. Never `sudo pip install` anything. On recent Ubuntu,
system Python will refuse `pip install` outside a venv anyway, which is the system protecting itself.

```
mkdir -p ~/wids && cd ~/wids
git clone https://github.com/pinakinsharma1708-rgb/WiDS-Learning-from-Sound.git course      # the course material; read it, never edit it
python3 -m venv .venv
source .venv/bin/activate              # run this every time you open a new terminal
python -m pip install --upgrade pip
```

Then install **PyTorch first**, using the selector at https://pytorch.org/get-started/locally/
(choose "Pip", your OS, and CPU unless you have an NVIDIA GPU). Then:

```
pip install -r course/requirements.txt
python course/Week_0/check_environment.py
```

`check_environment.py` is optional but handy: it prints your versions and tests that audio, plotting and PyTorch all work.
If something fails, send the mentors its output rather than a description. Skip it if you are working only in Google Colab.

Everything in this project is sized to run on a laptop CPU. A GPU makes Weeks 3 and 4 faster
but is never required.

To make the notebook kernel appear:

```
python -m ipykernel install --user --name wids-audio
jupyter lab
```

---

## 3. Git and GitHub

You will use Git every week, so learn it properly now. The ideas matter more than the commands.
Think of a commit as a snapshot with a message, a branch as a named pointer to a line of snapshots,
and a remote as someone else's copy of the same history.

1. Create a GitHub account if you do not have one.
2. Set your identity once:
   ```
   git config --global user.name  "Your Name"
   git config --global user.email "you@example.com"
   ```
3. Set up an **SSH key** so you can push without typing passwords (GitHub's guide is in the resources below).
4. Create your own **private** repository, clone it next to the course repository, and add your mentor as a collaborator.
   The full routine, with every command, is in [`git_workflow.md`](git_workflow.md). You will practise it in the assignment.

---

## 4. Python and NumPy, as much as you need

You do not need to be a Python expert. You do need to be comfortable with:

- lists, dicts, functions, classes at a basic level, reading a traceback
- NumPy arrays: shape, dtype, slicing, boolean masks, **broadcasting**, `axis=` arguments
- Matplotlib: figures and axes, subplots, labelling, saving a figure
- Jupyter: running cells in order, restarting the kernel, why hidden state bites

The habit this project rewards: before you write a `for` loop over samples, ask whether
the operation can be written on the whole array at once.

## 5. First contact with audio

Sound on a computer is a one-dimensional array of numbers and a sampling rate. That is all.
The assignment has you generate a tone, record your own voice, and find where you start and stop talking
using only NumPy. Week 1 builds directly on this.

---

## Suggested pacing

| Day | What |
|---|---|
| 1 | OS and shell, install tools, create the venv, run `check_environment.py` |
| 2 | Git concepts, SSH key, fork and clone, first commits |
| 3 to 4 | Python refresher if needed, NumPy and broadcasting |
| 5 | Matplotlib, audio arrays, assignment parts D and E |
| 6 | Finish assignment, open your pull request, tag, submit |

---

## Resources

Everything for this week is in [`resources.md`](resources.md), marked **Core** (expected) or **Go deeper** (optional).

---

## Things that will trip you up

- **`pip` says "externally-managed-environment".** You are outside your venv. `source .venv/bin/activate`.
- **`python` not found.** On Ubuntu the command is `python3` until the venv is active; inside the venv, `python` works.
- **Jupyter does not show your environment's packages.** The notebook is using a different kernel. Install the kernel from inside the venv (section 2) and select it.
- **`OSError: sndfile library not found`.** `sudo apt install libsndfile1`.
- **WSL is slow on file access.** Your files are under `/mnt/c`. Move them into your Linux home.
- **A script behaves differently in a notebook and in a terminal.** Almost always hidden notebook state. Restart the kernel and run all cells.
- **Windows line endings** (`^M` in error messages). Set `git config --global core.autocrlf input`.
- **Audio samples are not floats until you make them so.** `int16` WAV data ranges from -32768 to 32767. Divide, or read as float.

## Assignment

Open [`assignment.ipynb`](assignment.ipynb). Keep [`notes.md`](notes.md) beside you while you work, and [`resources.md`](resources.md) for the readings.

## Using Google Colab

You may run the assignment notebooks on Google Colab instead of your laptop. Setup for that is in [`../Week_1/datasets_and_protocol.md`](../Week_1/datasets_and_protocol.md) (last section). Whichever you use, the notebook you submit goes into your private repository.
