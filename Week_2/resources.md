# Week 2 resources

Readings and videos for this week, in the order you should meet them.
**Core** items are expected. **Go deeper** items are for when something has caught your interest.
Do not try to finish everything on this page.

## Intuition and the maths of backprop
| Resource | Use it for |
|---|---|
| 3Blue1Brown, [Neural networks playlist](https://www.youtube.com/playlist?list=PLZHQObOWTQDNU6R1_67000Dx_ZCJB-3pi): chapters 1 to 4 (what a network is, gradient descent, backpropagation, backpropagation calculus) | Core. Watch first |
| Michael Nielsen, [*Neural Networks and Deep Learning*](http://neuralnetworksanddeeplearning.com/): [Ch. 1](http://neuralnetworksanddeeplearning.com/chap1.html), [Ch. 2: How backpropagation works](http://neuralnetworksanddeeplearning.com/chap2.html), [Ch. 3: Improving the way neural networks learn](http://neuralnetworksanddeeplearning.com/chap3.html) | Core. The clearest written derivation of backprop |
| Stanford CS231n notes, [Backpropagation, intuitions](https://cs231n.github.io/optimization-2/) | Core. Computational graphs; gradient "gates" |
| Stanford CS231n notes, [Neural Networks Part 1](https://cs231n.github.io/neural-networks-1/), [Part 2: data and initialisation](https://cs231n.github.io/neural-networks-2/), [Part 3: learning and gradient checks](https://cs231n.github.io/neural-networks-3/) | Core. Read Part 3 before writing your gradient checker |
| Andrej Karpathy, [The spelled-out intro to neural networks and backpropagation: micrograd](https://www.youtube.com/watch?v=VMj-3S1tku0) (2.5 hours, [code](https://github.com/karpathy/micrograd)) | Go deeper. Watch it, then close it and write your own |
| Andrej Karpathy, [Building makemore, Part 4: Becoming a Backprop Ninja](https://www.youtube.com/watch?v=q8SA3rM6ckI) | Go deeper. Manual backprop through a real network. Stretch |

## Textbooks
| Resource | Use it for |
|---|---|
| Goodfellow, Bengio, Courville, [*Deep Learning*](https://www.deeplearningbook.org/): [Ch. 6 Deep Feedforward Networks](https://www.deeplearningbook.org/contents/mlp.html), [Ch. 8 Optimization for Training Deep Models](https://www.deeplearningbook.org/contents/optimization.html) (8.3 SGD, momentum; 8.5 adaptive methods; 8.4 initialisation) | Go deeper. Reference |
| Zhang, Lipton, Li, Smola, [*Dive into Deep Learning*](https://d2l.ai/), [Ch. 5 Multilayer Perceptrons](https://d2l.ai/chapter_multilayer-perceptrons/index.html) | Core as a second explanation, with code |
| Sebastian Ruder, [An overview of gradient descent optimization algorithms](https://www.ruder.io/optimizing-gradient-descent/) | Core. Momentum, RMSProp, Adam, side by side |
| Kingma and Ba, [Adam: A Method for Stochastic Optimization](https://arxiv.org/abs/1412.6980) | Go deeper. Read the algorithm box |

## PyTorch
| Resource | Use it for |
|---|---|
| PyTorch tutorials, [Learn the Basics](https://pytorch.org/tutorials/beginner/basics/intro.html) (tensors, datasets and dataloaders, build the model, autograd, optimization) | Core |
| PyTorch tutorials, [A Gentle Introduction to `torch.autograd`](https://pytorch.org/tutorials/beginner/blitz/autograd_tutorial.html) | Core |
| PyTorch tutorials, [What is `torch.nn` really?](https://pytorch.org/tutorials/beginner/nn_tutorial.html) | Core. Builds up from raw tensors to `nn.Module` |
