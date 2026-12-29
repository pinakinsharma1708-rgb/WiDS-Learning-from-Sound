# Week 3 notes

## Convolution output size

For input length `n`, kernel `k`, padding `p`, stride `s`, dilation `d` (one dimension):

```
n_out = floor( (n + 2p - d*(k-1) - 1) / s ) + 1
```

Parameters in a `Conv2d(C_in, C_out, k)` layer: `C_out * (C_in * k * k + 1)`. Note the independence from the input's height and width. That's parameter sharing.

## Receptive field

Track two numbers layer by layer: the receptive field `r` and the "jump" `j` (distance between adjacent outputs in input units). Start with `r = 1, j = 1`. For each layer with kernel `k` and stride `s`:

```
r ← r + (k - 1) * j
j ← j * s
```

Do it separately for the time axis and for the frequency axis. With `10 ms` hop, a jump of `j` frames is `10·j` ms.

## Regularisation menu

| Method | What it does | Typical knob |
|---|---|---|
| Weight decay (L2) | shrinks weights; prefers smoother functions | `1e-5` to `1e-2` (AdamW) |
| Dropout | randomly zeroes activations in training; ensemble-like effect | `0.1` to `0.5` |
| Early stopping | stops when validation loss stops improving | patience |
| Data augmentation | enlarges the training distribution with plausible variations | per augmentation |
| Batch norm | normalises activations per mini-batch; allows larger learning rates; mild regulariser | none |
| Smaller model | fewer parameters, less capacity | width / depth |

## Batch norm: train versus eval

In training mode it uses the current batch's mean and variance and updates running averages. In eval mode it uses the running averages. Hence `model.eval()` matters, and very small batches make the batch statistics noisy.

## Audio augmentations

- **Time shift:** roll or pad the waveform by up to, say, 100 ms.
- **Additive noise:** mix in background noise at a random SNR. `x_noisy = x + α n`, with
  `α = sqrt( P_x / (P_n · 10^(SNR/10)) )`, where `P` is mean power.
- **Time stretch / pitch shift:** change speed or pitch; more costly, can be done offline.
- **SpecAugment:** zero out (or set to the mean) a random band of mel channels and a random span of frames in the log-mel input.
- **Mixup:** train on `x = λ x_i + (1-λ) x_j`, `y = λ y_i + (1-λ) y_j` with `λ ~ Beta(α, α)`. Works in the spectrogram domain.

## Learning-rate schedules

- constant: simple baseline;
- step decay: drop by 10x at set epochs;
- cosine: smooth decay to near zero;
- one-cycle: warm up, then anneal. Often lets you train quickly.

Do a learning-rate range test first (increase the rate exponentially over one epoch and look at where the loss starts to rise).

## How to compare two models

1. Same data splits, same budget (epochs or wall-clock), same preprocessing.
2. Run each with `n ≥ 3` seeds; report mean ± std.
3. A difference smaller than about one standard deviation is not evidence of an improvement.
4. Change one thing at a time; otherwise you cannot say what helped.
5. Tune baselines as hard as you tune your own method. A tuned baseline beating an untuned fancy model is the usual state of affairs.

## Seeds in PyTorch

```
random.seed(s); np.random.seed(s); torch.manual_seed(s)
```

Exact reproducibility on a GPU needs more (see the PyTorch reproducibility notes); for this project, "same seeds, similar numbers" is enough.
