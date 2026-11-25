# Week 1 notes

## Sampling and the DFT

- Sampling at `fs` represents frequencies up to `fs / 2` (Nyquist). A component above that appears at a wrong, lower frequency: aliasing.
- For an `N`-point DFT of a signal sampled at `fs`:
  - bin `k` corresponds to the frequency `k * fs / N`
  - frequency spacing (resolution) is `fs / N = 1 / (N / fs) = 1 / duration`
- `np.fft.rfft` of a real signal of length `N` returns `N // 2 + 1` bins (0 Hz to Nyquist).

## STFT

Cut the signal into frames of length `L` with hop `H`, multiply each by a window `w[n]`, take the DFT of each:

```
X[k, m] = sum_n  x[n + m*H] * w[n] * exp(-2πi k n / L)
```

- Frequency resolution: `fs / L`. Time resolution: about `L / fs`. You cannot improve both with a single window length. This is the same trade-off as the uncertainty principle.
- A rectangular window has the narrowest main lobe but large sidelobes (leakage). Hann, Hamming, etc. trade a wider main lobe for much lower sidelobes.
- Typical speech settings: 20 to 30 ms windows, 10 ms hop.
- Power spectrogram: `|X|^2`. In decibels: `10 log10(|X|^2 + eps)`.

## Mel scale and MFCC

One common mel formula: `m = 2595 * log10(1 + f / 700)`. It is roughly linear below 1 kHz and logarithmic above, loosely imitating how we resolve pitch.

Pipeline: power spectrogram → multiply by triangular mel filters (a matrix of shape `(n_mels, n_freq)`) → take log → (optional) DCT → keep the first few coefficients.

Why each step:
- mel filters: reduce dimension and match perceptual spacing;
- log: compress dynamic range, turn multiplicative gain into additive offset;
- DCT: decorrelate neighbouring bands; low coefficients describe the smooth spectral envelope, which carries the vowel/timbre information.

MFCCs discard fine harmonic detail (pitch). That helps for words and hurts for, say, telling instruments apart at the same envelope.

## The ML workflow

```
raw audio → features X (n_samples, n_features) → split → fit on train → tune on validation → test once
```

- **Training error** tells you whether the model can fit. **Validation error** tells you how it generalises. A large gap suggests variance (overfitting); both high suggests bias (underfitting).
- **k-fold cross-validation** averages validation scores over `k` splits. It estimates the *method's* performance, with a spread you can inspect. It does not make the test set unnecessary.
- **Learning curve:** score versus training-set size. If validation score is still climbing at the full size, more data would help; if train and validation have converged at a poor score, the model class is too weak or the features are.

## The models in one paragraph each

- **k-NN:** predict the majority label among the `k` closest training points. `k` small: flexible, noisy; `k` large: smooth, biased. Needs scaled features. Slow at prediction time.
- **Logistic regression:** a linear score per class, passed through softmax; trained by minimising cross-entropy. `C` is the *inverse* regularisation strength.
- **Linear SVM:** a maximum-margin linear boundary. Large `C` = few margin violations allowed.
- **RBF SVM:** the same idea in an implicit infinite-dimensional space; `gamma` sets how local each training point's influence is. Large `gamma` = overfitting.
- **Decision tree:** repeated axis-aligned splits chosen to reduce impurity (Gini or entropy). Deep trees overfit.
- **Random forest:** many trees on bootstrap samples with random feature subsets, averaged. Reduces variance. Few hyperparameters that matter a lot.

## Metrics

- **Accuracy:** fraction correct. Misleading with imbalance.
- **Precision / recall / F1** per class: `F1 = 2PR / (P + R)`. **Macro-F1** averages F1 over classes, so every class counts equally.
- **Confusion matrix:** rows true, columns predicted (scikit-learn's convention). Read the off-diagonal cells.

## Leakage, with examples

Information from outside the training set (or from the label itself) reaches the model during training.
- Fitting a scaler or PCA on all data before splitting.
- Near-duplicate samples in train and test (clips cut from the same recording).
- Choosing features by looking at their correlation with the label on the full dataset.
- Tuning on the test set repeatedly. This is leakage through *you*.

A model that looks too good usually has a leak. Investigate before you celebrate.
