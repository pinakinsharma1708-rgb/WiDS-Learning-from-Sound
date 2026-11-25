# Learning from Sound

### Machine learning for audio classification, from first principles to modern architectures

Winter in Data Science (WiDS), IIT Bombay. Mentor: `Pinakin Sharma` · Contact: `25b1218@iitb.ac.in` · 
---

Over the next six weeks you will teach a computer to recognise sounds: spoken keywords and everyday noises such as
rain, a barking dog or a chainsaw. The task stays the same for the whole project, and your methods change. You will start with
hand-built features and an SVM, move through a neural network you write yourself and a convolutional network, arrive at attention
and transfer learning, and finish by asking when your models break and why.

Staying on one task lets you see what each new idea buys you, in a table where every row is measured the same way. By the end you
will have a private repository of your own work, a results table you can defend, and a report.

## What you will be able to do

- Turn raw audio into spectrograms and MFCCs, and explain each step
- Run a machine learning experiment that does not fool itself: proper splits, cross-validation, seeds, ablations
- Derive and implement backpropagation, and then use PyTorch knowing what it does for you
- Build, train and diagnose convolutional, recurrent and attention-based models
- Use pretrained models, and measure when pretraining is actually worth it
- Measure calibration, robustness to noise and computational cost, and write up what you find

## Who this is for

First- and second-year students comfortable with first-year calculus and linear algebra (derivatives, the chain rule, matrices, vectors,
basic probability). Some programming helps; Week 0 fills the gaps. You do not need prior machine learning, signal processing or Linux.

## The plan

Week folders appear in this repository as each week begins.

| Week | Theme | What you learn | What you build |
|---|---|---|---|
| 0 | Getting set up | Linux/WSL, shell, Git and GitHub, Python environments, NumPy, Matplotlib, audio as arrays | A working environment, a Git history, a speech-activity detector in NumPy |
| 1 | Sound as data, first models | Sampling, Fourier transform, STFT, mel spectrograms, MFCCs; train/validation/test, cross-validation, bias and variance, k-NN, logistic regression, SVM, random forest | Your own STFT and mel filterbank; classical baselines on both datasets; a leakage experiment |
| 2 | Neural networks from scratch | Perceptron to MLP, softmax and cross-entropy, backpropagation, gradient checking, SGD/momentum/Adam, initialisation, PyTorch fundamentals | A NumPy network with hand-written backprop, then the same in PyTorch, then on audio |
| 3 | Convolutions and honest experiments | Convolution, receptive field, batch norm, dropout, weight decay, augmentation (SpecAugment, mixup), learning-rate schedules | CNNs for both datasets; a controlled ablation study over several seeds |
| 4 | Sequences, attention, transfer | RNN/GRU, CRNN, self-attention, Transformer encoders, pretrained models, linear probing, fine-tuning | Attention from scratch; a small Transformer; a data-efficiency study of transfer learning |
| 5 | Robustness and the final report | Error analysis, calibration, noise robustness, denoising front-ends, cost measurement, technical writing | Final analysis, report and talk |

## What is in each week folder

```
Week_N/
├── README.md         the week's guide: goals, order of study, pitfalls
├── resources.md      videos, book chapters, papers, docs (Core and Go deeper)
├── notes.md          reference sheet: formulas, conventions, how to read results
└── assignment.ipynb  the assignment: tasks, questions, checkpoints
```

A few weeks have one more file: `Week_0/git_workflow.md` (every Git command you need), `Week_1/datasets_and_protocol.md`
(datasets, splits, metrics: the shared rules) and `Week_5/report_template.md`.

## How this works

You use **two repositories**:

- **This one (the course repo)** is public and read-only. Clone it once and `git pull` each week for new material. Never edit it.
- **Your own private repo** is where you do and submit all your work. Your mentor is its only other reader.

Week 0 sets both up, step by step, in [`Week_0/git_workflow.md`](Week_0/git_workflow.md).

## How to use a week

1. Read the week's `README.md` through once, quickly. Look at the checklist of things you should understand.
2. Work through `resources.md` in order. *Core* items are expected; *Go deeper* items are for when something has caught your interest.
3. Open `assignment.ipynb` before you start studying, not after. It will tell you what to look for while you read.
4. Keep `notes.md` open while you code. It is a reference, not a substitute for the reading.
5. Do the assignment in your own copy of the notebook. Where it says "explain", write sentences.
6. Submit as described in `Week_0/git_workflow.md`.

This repository is a guide, not a recipe. It tells you what to learn, where to learn it and what to build. It will not tell you how to write your code.
Getting stuck for a while and then working it out is how this material sticks; we are around when you've been stuck for *too* long.

## Pace

Plan on **8 to 12 hours a week**. Weeks 2 and 3 are the heaviest. If you fall behind, tell us early. It is far better to complete
Weeks 0 to 4 well than to rush through Week 5.

## Compute

Everything runs on an ordinary laptop CPU, and in Google Colab too. A GPU makes Weeks 3 and 4 quicker but is not required.
Cached features, small models and short experiments are what make this work, and they are good habits regardless.

## Ground rules

- Discuss ideas freely; write your own code and your own report.
- Cite everything you borrow: a tutorial snippet, a paper's repository, a friend's idea.
- Do not look at the test set until the protocol says you may.
- Report negative results. "I tried X and it didn't help" is a finding.
- Be kind to each other in the group; everyone starts somewhere different.

## Assessment

Weekly assignments (50%), final report (30%), repository quality and talk (20%). Details in [`Week_5/report_template.md`](Week_5/report_template.md).
Method counts for more than the headline number.

