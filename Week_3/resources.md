# Week 3 resources

Readings and videos for this week, in the order you should meet them.
**Core** items are expected. **Go deeper** items are for when something has caught your interest.
Do not try to finish everything on this page.

## Convolutional networks
| Resource | Use it for |
|---|---|
| Stanford CS231n notes, [Convolutional Neural Networks](https://cs231n.github.io/convolutional-networks/) | Core. Shapes, parameter counts, layer patterns |
| Chris Olah, [Understanding Convolutions](https://colah.github.io/posts/2014-07-Understanding-Convolutions/) | Core. Intuition |
| Zhang et al., [*Dive into Deep Learning*](https://d2l.ai/), [Ch. 7 Convolutional Neural Networks](https://d2l.ai/chapter_convolutional-neural-networks/index.html) and [Ch. 8 Modern CNNs](https://d2l.ai/chapter_convolutional-modern/index.html) (batch norm, ResNet) | Core. Explanations with runnable code |
| Goodfellow et al., [*Deep Learning*](https://www.deeplearningbook.org/), [Ch. 9 Convolutional Networks](https://www.deeplearningbook.org/contents/convnets.html) | Go deeper |
| Stanford [CS231n](https://cs231n.stanford.edu/) lecture videos on convolutional networks (the 2017 lecture series is on YouTube; search the course title) | Go deeper |
| He et al., [Deep Residual Learning for Image Recognition](https://arxiv.org/abs/1512.03385) | Go deeper. Skip connections |

## Regularisation, normalisation, optimisation practice
| Resource | Use it for |
|---|---|
| Goodfellow et al., [Ch. 7 Regularization for Deep Learning](https://www.deeplearningbook.org/contents/regularization.html) | Core. L2, early stopping, dropout, augmentation |
| Andrej Karpathy, [Building makemore, Part 3: Activations, Gradients, BatchNorm](https://www.youtube.com/watch?v=P6sfmUTpUmc) | Core. What goes wrong inside a network and how normalisation helps |
| Andrej Karpathy, [A Recipe for Training Neural Networks](https://karpathy.github.io/2019/04/25/recipe/) | Core. Read this twice: once now, once before the final project |
| Ioffe and Szegedy, [Batch Normalization](https://arxiv.org/abs/1502.03167) | Go deeper |
| Srivastava et al., [Dropout: A Simple Way to Prevent Neural Networks from Overfitting](https://jmlr.org/papers/v15/srivastava14a.html) | Go deeper |
| Google Research, [Deep Learning Tuning Playbook](https://github.com/google-research/tuning_playbook) | Go deeper. How practitioners tune; read the section on learning-rate and batch size |

## Audio-specific
| Resource | Use it for |
|---|---|
| Salamon and Bello, [Deep Convolutional Neural Networks and Data Augmentation for Environmental Sound Classification](https://arxiv.org/abs/1608.04363) | Core. A CNN on ESC-style data and which augmentations helped |
| Park et al., [SpecAugment](https://arxiv.org/abs/1904.08779) | Core. The idea is a few lines of code |
| Zhang et al., [mixup: Beyond Empirical Risk Minimization](https://arxiv.org/abs/1710.09412) | Core |
| Zhang et al., [Hello Edge: Keyword Spotting on Microcontrollers](https://arxiv.org/abs/1711.07128) | Go deeper. Compares small CNNs, RNNs and depthwise-separable CNNs by accuracy and cost |
| Warden, [Speech Commands dataset paper](https://arxiv.org/abs/1804.03209) | Reference. Baselines and evaluation |

## PyTorch
| Resource | Use it for |
|---|---|
| PyTorch docs, [`torch.nn` layers](https://pytorch.org/docs/stable/nn.html) (`Conv2d`, `BatchNorm2d`, `Dropout`, `AdaptiveAvgPool2d`) and [`torch.optim.lr_scheduler`](https://pytorch.org/docs/stable/optim.html#how-to-adjust-learning-rate) | Reference |
| PyTorch, [Reproducibility notes](https://pytorch.org/docs/stable/notes/randomness.html) | Core. For seeds |
