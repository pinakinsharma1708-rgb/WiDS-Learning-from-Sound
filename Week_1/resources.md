# Week 1 resources

Readings and videos for this week, in the order you should meet them.
**Core** items are expected. **Go deeper** items are for when something has caught your interest.
Do not try to finish everything on this page.

## Part A: signals and audio features

| Resource | Use it for |
|---|---|
| 3Blue1Brown, [But what is the Fourier Transform?](https://www.youtube.com/watch?v=spUNpyF58BY) | Core. Intuition, before any formulas |
| Allen Downey, [*Think DSP*](https://greenteapress.com/wp/think-dsp/) ([PDF](https://greenteapress.com/thinkdsp/thinkdsp.pdf)), Ch. 1 Sounds and signals, Ch. 2 Harmonics, Ch. 3 Non-periodic signals, Ch. 4 Noise | Core. Free book, written for programmers, in Python |
| Haytham Fayek, [Speech Processing for Machine Learning: Filter banks, MFCCs](https://haythamfayek.com/2016/04/21/speech-processing-for-machine-learning.html) | Core. The step-by-step derivation to follow when you implement the mel filterbank |
| Meinard Müller, [*Fundamentals of Music Processing* notebooks](https://www.audiolabs-erlangen.de/resources/MIR/FMP/C0/C0.html), chapter 2 (Fourier analysis of signals) | Go deeper. Careful, notebook-based, with the maths done properly |
| Valerio Velardo, *Audio Signal Processing for Machine Learning* (YouTube series, search the title; watch "Understanding Audio Signals", "Types of Audio Features", "How to Extract Audio Features") | Core. Short videos, ML-oriented |
| librosa, [Basic usage tutorial](https://librosa.org/doc/latest/tutorial.html) and [`feature.mfcc`](https://librosa.org/doc/latest/generated/librosa.feature.mfcc.html) | Reference. Read the docs of whatever you call |
| Julius O. Smith, [*Mathematics of the DFT*](https://ccrma.stanford.edu/~jos/mdft/) | Go deeper. The definitive free reference |

## Part B: machine learning

| Resource | Use it for |
|---|---|
| StatQuest, [Machine Learning playlist](https://www.youtube.com/playlist?list=PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF). Watch: *Bias and Variance*, *Cross Validation*, *Confusion Matrix*, *Decision Trees*, *Random Forests*, *Support Vector Machines* | Core. Short, visual, accurate |
| Stanford CS229 (Andrew Ng), [lecture playlist](https://www.youtube.com/playlist?list=PLoROMvodv4rMiGQp3WXShtMGgzqpfVfbU). Lectures on linear and logistic regression, and on SVMs | Go deeper. The mathematical treatment |
| James, Witten, Hastie, Tibshirani, Taylor, [*An Introduction to Statistical Learning with Python*](https://www.statlearning.com/) (free PDF): Ch. 2 Statistical Learning, Ch. 4 Classification, Ch. 5 Resampling Methods, Ch. 8 Tree-Based Methods, Ch. 9 Support Vector Machines | Core. Read Ch. 2 and Ch. 5 in full; skim the rest as you meet each model |
| Hastie, Tibshirani, Friedman, [*The Elements of Statistical Learning*](https://hastie.su.domains/ElemStatLearn/) (free PDF): Ch. 7 Model Assessment and Selection | Go deeper. Best treatment of bias-variance and cross-validation |
| scikit-learn, [Cross-validation](https://scikit-learn.org/stable/modules/cross_validation.html) | Core |
| scikit-learn, [Metrics and scoring](https://scikit-learn.org/stable/modules/model_evaluation.html) | Core |
| scikit-learn, [Common pitfalls and recommended practices](https://scikit-learn.org/stable/common_pitfalls.html) | Core. Read before the leakage experiment |
| scikit-learn, [User guide](https://scikit-learn.org/stable/user_guide.html): Nearest Neighbors, Linear Models (logistic regression), SVM, Ensembles (random forests) | Reference |
| Aurélien Géron, *Hands-On Machine Learning with Scikit-Learn, Keras and TensorFlow*, Ch. 3 Classification (code on [GitHub](https://github.com/ageron/handson-ml3)) | Go deeper. Book-length alternative |
