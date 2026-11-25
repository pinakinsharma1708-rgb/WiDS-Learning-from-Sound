# Week 1: Sound as data, and your first models

**Budget:** 10 to 12 hours. **Needs:** a working Week 0 environment, and the two datasets downloaded
(see [`Week_1/datasets_and_protocol.md`](../Week_1/datasets_and_protocol.md)).

This week has two halves that meet at the end. The first half turns a waveform into something a model can
use. The second half is the machine learning workflow itself: splitting data, fitting simple models,
measuring them honestly, and noticing when you are fooling yourself. Do not rush the second half.
The mistakes you learn to avoid here (leakage, tuning on the test set, trusting one split) will be
present in every week after this one.

---

## What you should understand by the end

You are done when you can explain each of these without looking anything up.

**Signals**
- [ ] What sampling does to a signal, and why anything above `fs/2` is lost or aliased
- [ ] What the DFT computes, what bin `k` of an `N`-point DFT corresponds to in Hz
- [ ] Why we cut a signal into short windowed frames before taking Fourier transforms, and what the window function is for
- [ ] The time-frequency trade-off: why a longer window sharpens frequency and blurs time
- [ ] What a spectrogram, a mel spectrogram and an MFCC each are, and what each throws away

**Machine learning basics**
- [ ] The difference between training, validation and test data, and what each is for
- [ ] Overfitting and underfitting; how bias and variance show up in a learning curve
- [ ] Why we need cross-validation and what it estimates
- [ ] Accuracy versus macro-F1; how to read a confusion matrix
- [ ] How k-NN, logistic regression, SVMs (linear and RBF) and random forests make a decision, and which hyperparameter controls each one's flexibility
- [ ] What data leakage is, with at least two examples

---

## Suggested order

### Part A: from waveform to features (about 4 hours)

1. **Intuition for Fourier.** Watch the 3Blue1Brown video below before you open any formula. Then read the first chapters of *Think DSP*.
2. **Frames, windows, STFT.** Why a single FFT of a whole clip is nearly useless for speech; what the STFT does about it. Do the calculation of resolution by hand for two window lengths.
3. **Mel and MFCC.** The mel scale, a bank of triangular filters, a logarithm, then a DCT. Know what each step is for.

### Part B: the ML workflow (about 6 hours)

4. **Set up the problem.** Features `X`, labels `y`, train/validation/test. Read about `sklearn` pipelines.
5. **Baselines first.** A majority-class predictor. If you cannot beat it, your pipeline has a bug.
6. **Models.** Fit k-NN, logistic regression, linear and RBF SVM, random forest. Learn what the main hyperparameter of each does.
7. **Evaluation.** Cross-validation done correctly. Learning curves. Confusion matrices.
8. **Leakage.** Read the scikit-learn pitfalls page; the assignment contains an experiment that shows leakage on real data.

---

## Resources

Everything for this week is in [`resources.md`](resources.md), marked **Core** (expected) or **Go deeper** (optional).

---

## Things that will trip you up

- **Librosa defaults are not your defaults.** `librosa.stft` centres frames by padding (`center=True`); the number of frames you get is not `1 + (N - L) // H`. If you compare your STFT to librosa's, match the settings first.
- **Magnitude, power, and dB.** A spectrogram can mean `|X|`, `|X|^2` or `20 log10 |X|`. Decide, and label your plots.
- **`log(0)`.** Spectrograms contain zeros. Add a small constant, or clip.
- **MFCCs from different libraries rarely match exactly.** Differences in the mel formula, filter normalisation and DCT type are enough. Document what you use; do not chase bit-for-bit equality.
- **Scaling before cross-validation.** `StandardScaler().fit(X)` on all of `X` and then cross-validating is leakage. Use a `Pipeline` so scaling is refit inside each fold.
- **ESC-50 folds exist for a reason.** Look at how the README says the clips were made. A random split of ESC-50 puts near-identical audio in both train and test.
- **k-NN and SVMs need scaled features.** Random forests do not. Find out why.
- **High accuracy can be an accident of class balance.** Compare to the majority-class baseline, always.
- **Do not tune on the test fold.** See the protocol. The test fold is touched once, at the end of the week.

## Assignment

Open [`assignment.ipynb`](assignment.ipynb). Keep [`notes.md`](notes.md) beside you while you work, and [`resources.md`](resources.md) for the readings.
