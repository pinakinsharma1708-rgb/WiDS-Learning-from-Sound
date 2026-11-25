# Datasets and benchmark protocol

Every number you report in this project must follow these rules. They exist so that your Week 1 SVM and your Week 4
Transformer can be compared honestly, with each other and with your batch-mates. Read this file before you start Week 1.

---

## 1. Get the data

Put both datasets **outside your repositories**, in `~/wids/data/`.

```
~/wids/data/
├── ESC-50/                  2,000 clips, 50 classes
│   ├── audio/               2000 wav files
│   └── meta/esc50.csv
└── speech_commands_v0.02/   keyword spotting
    ├── yes/  no/  up/ ...   one folder per word
    ├── _background_noise_/
    ├── validation_list.txt
    └── testing_list.txt
```

### ESC-50
```
mkdir -p ~/wids/data && cd ~/wids/data
git clone --depth 1 https://github.com/karolpiczak/ESC-50.git ESC-50
```
- Repository and README (class list, folds, baseline numbers): https://github.com/karolpiczak/ESC-50
- Paper: K. Piczak, "ESC: Dataset for Environmental Sound Classification", ACM Multimedia 2015, https://doi.org/10.1145/2733373.2806390

Five-second clips, 44.1 kHz, 40 clips per class, divided into 5 folds. The `fold` column in `meta/esc50.csv` matters a great deal;
read the README to find out why.

### Speech Commands v0.02
```
cd ~/wids/data
curl -O http://download.tensorflow.org/data/speech_commands_v0.02.tar.gz
mkdir -p speech_commands_v0.02
tar -xzf speech_commands_v0.02.tar.gz -C speech_commands_v0.02
```
- Paper: P. Warden, "Speech Commands: A Dataset for Limited-Vocabulary Speech Recognition", https://arxiv.org/abs/1804.03209
- The archive is about 2.3 GB. Budget about 4 GB for raw data and a few more for cached features.
- You only need ten of the words. Once you have read this protocol you may delete the other word folders.

One-second clips at 16 kHz.

---

## 2. The two tasks

| | ESC-50 | Speech Commands (10 words) |
|---|---|---|
| What it is | environmental sounds: dog, rain, chainsaw, ... | spoken keywords |
| Classes | 50 | 10: `yes no up down left right on off stop go` |
| Clip length | 5 s | 1 s (zero-pad shorter clips to 16,000 samples) |
| Size | 2,000 clips | tens of thousands of clips |
| Why we use it | small data: overfitting, cross-validation, transfer learning | more data: architecture comparisons, robustness |

The contrast is deliberate. A model that wins on 2,000 clips often loses on 40,000, and finding out why is part of the project.

## 3. Audio standard

Mono, **16 kHz**, float32 in [-1, 1], for both datasets. ESC-50 is 44.1 kHz at source, so you resample it once and cache the result.
(What this costs you is a good Week 5 question.)

## 4. Splits

**ESC-50.** Use the official `fold` column.
- Folds 1 to 4: training and model selection (for example 4-fold cross-validation, or fold 4 as validation).
- Fold 5: **test**. Do not look at it while you are developing a model.

**Speech Commands.** Use the files shipped with the dataset.
- Every path listed in `testing_list.txt` is test.
- Every path listed in `validation_list.txt` is validation.
- Everything else, restricted to the ten words, is training.
- These lists are split by speaker. Do not replace them with a random split of your own.

## 5. Test-set discipline

1. Pick hyperparameters and architectures on validation data only.
2. Evaluate on the test set once per finished model, and write down which checkpoint it was.
3. If you notice you are tuning against the test number, stop, and say so in your report. We would rather read that sentence than a suspiciously good result.
4. Anything that learns from data (a scaler, mean and variance for normalisation, PCA) is fit on training data only.

## 6. Metrics

- Always: accuracy and macro-averaged F1.
- Always: the confusion matrix for your best model.
- From Week 3: mean and standard deviation over at least 3 random seeds.
- Week 5: expected calibration error, accuracy versus SNR, parameter count, latency.

## 7. Default feature configuration

You are free to change these, but you must say what you changed and why.

- Log-mel spectrogram, 16 kHz, 25 ms window, 10 ms hop, 40 to 64 mel bands, log(x + small constant).
- Normalise using statistics from the training set.

## 8. How to report a result

One row per model, in one table that grows over six weeks. It lives in `results.md` at the root of your private repo.

| Week | Model | Dataset | Params | Val | Test (mean ± std) | Seeds | Notes |
|---|---|---|---|---|---|---|---|

## 9. Caching

Computing spectrograms inside the training loop is slow and makes every experiment cost minutes. Compute features once, save them
(`np.save`), and load them. Keep the cache out of git; `.gitignore` already does that.

---

## 10. Working in Google Colab (optional)

Everything in this project also runs in Colab. Differences you must handle:

- **Colab forgets files when a session ends.** Put the datasets and your cached features in Google Drive, in `MyDrive/wids/data/`, so you only download them once. Download in a Colab cell with `!curl -O ...` and extract into that Drive folder.
- **Reading thousands of small files from Drive is slow.** Compute features once, save them as `.npy`, and load those.
- **Install packages at the top of each session:** `!pip install -q librosa soundfile`
- **GPU:** Runtime → Change runtime type → GPU. Helpful in Weeks 3 and 4, never required.
- **Every notebook begins with a setup cell** that detects Colab, mounts Drive and sets `DATA_DIR`. Use it unchanged.
- **Submitting:** Colab links are not submissions. Download the `.ipynb` and commit it (see `Week_0/git_workflow.md`).
