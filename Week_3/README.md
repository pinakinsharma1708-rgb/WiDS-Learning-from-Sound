# Week 3: Convolutional networks, regularisation and honest experiments

**Budget:** 10 to 12 hours. **Needs:** Week 2's training loop; cached log-mel features.

A spectrogram is an image-like object with structure that an MLP on summary statistics ignores:
a word is a pattern *in time and frequency* that can appear slightly earlier, later or at a different pitch.
Convolutions encode exactly that assumption. This week you build convolutional networks for both datasets, and,
more importantly, learn to **run experiments** you can trust. The ablation study in the assignment is the
heart of the week, and the habit it builds (change one thing, repeat with several seeds, ask whether the
difference is bigger than the noise) is the part that carries over to everything you do later.

---

## What you should understand by the end

- [ ] What a convolution layer computes, and how its output shape depends on kernel size, stride, padding and dilation
- [ ] Parameter sharing and translation equivariance; what pooling adds
- [ ] Receptive field: how to compute it layer by layer, and what size you want for your task
- [ ] What batch normalisation does during training and at test time
- [ ] Dropout, weight decay (L2), early stopping: what each does to the bias-variance trade-off
- [ ] Data augmentation for audio: time shift, additive noise, time and frequency masking (SpecAugment), mixup
- [ ] Learning-rate schedules, and why the learning rate is the most important hyperparameter
- [ ] How to compare two models fairly: same budget, several seeds, a table with spread
- [ ] How to diagnose a failing run from its curves

---

## Suggested order

### Part A: convolutions (about 3 hours)
Read the CS231n notes and the colah post on convolutions, then compute the output shape of a small CNN by hand,
and its parameter count. Implement a single 2-D convolution with loops in NumPy for a small input and check it against
`torch.nn.functional.conv2d`. It's slow and instructive.

### Part B: a baseline CNN (about 3 hours)
Build a small CNN on log-mel input for Speech Commands. Get a training curve you believe, then repeat on ESC-50 and notice how different the picture is.

### Part C: the ablation study (about 4 hours)
This is the main task. Add one technique at a time, with several seeds each, and build the results table.

### Part D: failure modes (about 2 hours)
Break your own training on purpose in three ways, and read the symptoms.

---

## Resources

Everything for this week is in [`resources.md`](resources.md), marked **Core** (expected) or **Go deeper** (optional).

---

## Things that will trip you up

- **Normalisation statistics.** Compute the mean and standard deviation of your log-mel features on the training set only, then reuse them everywhere.
- **Input shape.** `Conv2d` expects `(batch, channels, height, width)`. A log-mel is one channel, so you must add the channel axis.
- **Evaluating in train mode.** BatchNorm and Dropout behave differently in `model.train()` and `model.eval()`. Forget to switch, and your validation numbers are noise.
- **Augmentation on the validation set.** Augment training data only.
- **Seeds.** One run proves nothing. Three runs with a spread is the minimum.
- **Comparing unequal budgets.** If a technique needs 3x more epochs to converge, say so; do not compare at a fixed small number of epochs and call it a loss.
- **Too-big networks for tiny data.** ESC-50 has 1,600 training clips in folds 1 to 4. A network with millions of parameters will memorise them.
- **Dropout and BatchNorm interactions.** Dropout before BatchNorm can hurt; try different placements.
- **Confusing "better" with "within noise".** If your standard deviation across seeds is 1.2 points and your improvement is 0.8, you have not shown an improvement.
- **Timings.** Cache features; do not recompute spectrograms every epoch unless the augmentation requires it.

## Assignment

Open [`assignment.ipynb`](assignment.ipynb). Keep [`notes.md`](notes.md) beside you while you work, and [`resources.md`](resources.md) for the readings.
