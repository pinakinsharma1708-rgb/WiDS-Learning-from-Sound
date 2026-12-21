# Week 4 resources

Readings and videos for this week, in the order you should meet them.
**Core** items are expected. **Go deeper** items are for when something has caught your interest.
Do not try to finish everything on this page.

## Recurrent models
| Resource | Use it for |
|---|---|
| Chris Olah, [Understanding LSTM Networks](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) | Core |
| Andrej Karpathy, [The Unreasonable Effectiveness of Recurrent Neural Networks](https://karpathy.github.io/2015/05/21/rnn-effectiveness/) | Core |
| Zhang et al., [*Dive into Deep Learning*](https://d2l.ai/), [Ch. 9 Recurrent Neural Networks](https://d2l.ai/chapter_recurrent-neural-networks/index.html) and [Ch. 10 Modern Recurrent Neural Networks](https://d2l.ai/chapter_recurrent-modern/index.html) | Core. Includes GRU and LSTM |
| Goodfellow et al., [*Deep Learning*](https://www.deeplearningbook.org/), [Ch. 10 Sequence Modeling](https://www.deeplearningbook.org/contents/rnn.html) | Go deeper |
| Choi et al., [Convolutional Recurrent Neural Networks for Music Classification](https://arxiv.org/abs/1609.04243) | Core. The CRNN design for spectrograms |

## Attention and Transformers
| Resource | Use it for |
|---|---|
| 3Blue1Brown, [Deep learning playlist](https://www.youtube.com/playlist?list=PLZHQObOWTQDNU6R1_67000Dx_ZCJB-3pi), the chapters on transformers and attention | Core. Watch first, for the picture |
| Jay Alammar, [The Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/) | Core |
| Vaswani et al., [Attention Is All You Need](https://arxiv.org/abs/1706.03762) | Core. Read sections 3.1 to 3.3 and 3.5 |
| Zhang et al., [*Dive into Deep Learning*](https://d2l.ai/), [Ch. 11 Attention Mechanisms and Transformers](https://d2l.ai/chapter_attention-mechanisms-and-transformers/index.html) | Core. With code, in small steps |
| Harvard NLP, [The Annotated Transformer](https://nlp.seas.harvard.edu/annotated-transformer/) | Go deeper. Line-by-line implementation. Read after you've tried your own |
| Dosovitskiy et al., [An Image is Worth 16x16 Words (ViT)](https://arxiv.org/abs/2010.11929) | Go deeper. Treating a 2-D array as a sequence of patches |
| Gong, Chung, Glass, [AST: Audio Spectrogram Transformer](https://arxiv.org/abs/2104.01778) | Core. A ViT on log-mel spectrograms; read for the design and the role of pretraining |
| Berg, O'Connor, Cruz, [Keyword Transformer](https://arxiv.org/abs/2104.00769) | Go deeper. Transformers for exactly Speech Commands |

## Transfer learning
| Resource | Use it for |
|---|---|
| Stanford CS231n, [Transfer Learning notes](https://cs231n.github.io/transfer-learning/) | Core. Frozen features versus fine-tuning, and when each is wise |
| PyTorch tutorials, [Transfer Learning for Computer Vision](https://pytorch.org/tutorials/beginner/transfer_learning_tutorial.html) | Core. The mechanics |
| Yosinski et al., [How transferable are features in deep neural networks?](https://arxiv.org/abs/1411.1792) | Go deeper |
| torchvision, [Pretrained models](https://pytorch.org/vision/stable/models.html) (ResNet-18) | Reference |
| torchaudio, [Pipelines](https://pytorch.org/audio/stable/pipelines.html) (pretrained speech models, e.g. the wav2vec 2.0 pipelines) | Reference |
| Baevski et al., [wav2vec 2.0](https://arxiv.org/abs/2006.11477) | Go deeper |
| Kong et al., [PANNs: Large-Scale Pretrained Audio Neural Networks](https://arxiv.org/abs/1912.10211) | Go deeper. Pretrained audio CNNs; what pretraining data buys |
