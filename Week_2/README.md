# Week 2: Neural networks from scratch

**Budget:** 10 to 12 hours. **Needs:** your Week 1 feature pipeline and a rested relationship with the chain rule.

Last week you chose features by hand and let a model draw a boundary through them. This week the
model learns its own intermediate features, and you find out how. The core of the week is
**backpropagation**. You will derive it, implement it in NumPy with no autograd, and check it numerically.
Only after that do you meet PyTorch, so that `loss.backward()` is something you could have written, rather than magic.

If you take one thing from this week: a neural network is a composition of simple differentiable functions, and
training is gradient descent on that composition. Everything else is engineering.

---

## What you should understand by the end

- [ ] A single neuron, a layer, and a multilayer perceptron, as matrix operations with explicit shapes
- [ ] Why we need a non-linearity, and what happens to a stack of linear layers without one
- [ ] Softmax and cross-entropy: what they compute, why their gradient with respect to the logits is `p - y`
- [ ] Backpropagation as repeated application of the chain rule, layer by layer, with shapes
- [ ] Why we gradient-check, and what a good relative error looks like
- [ ] Stochastic gradient descent, mini-batches, momentum, Adam: what each changes
- [ ] Why initialisation matters (vanishing and exploding signals), and what He and Xavier initialisation do
- [ ] How PyTorch implements all of this: tensors, `autograd`, `nn.Module`, `Dataset`/`DataLoader`, the training loop
- [ ] Two sanity checks every practitioner runs: the loss at initialisation, and overfitting a single batch

---

## Suggested order

### Part A: the idea (about 3 hours)
Watch the 3Blue1Brown series straight through. Then read Nielsen's chapters 1 and 2.
Do the derivation of backprop **on paper** for a two-layer network before you open the video that does it.

### Part B: build it (about 5 hours)
Implement forward and backward passes in NumPy for: a linear layer, ReLU, tanh, softmax cross-entropy.
Write a numerical gradient checker. Train on a small dataset where you know the answer. Then add momentum and Adam.

### Part C: PyTorch (about 3 hours)
Re-implement the same network in PyTorch. Verify that its gradients agree with yours. Write a clean training loop with a validation pass.

### Part D: apply it (about 2 hours)
Train the network on your Week 1 MFCC features. Compare with the SVM. Look at where it wins or loses and think about why.

---

## Resources

Everything for this week is in [`resources.md`](resources.md), marked **Core** (expected) or **Go deeper** (optional).

---

## Things that will trip you up

- **Shapes.** Write the shape of every array in a comment. Most backprop bugs are a transposed matrix or a missing `1 / batch_size`.
- **Softmax overflow.** Subtract the row maximum before exponentiating. Use the log-sum-exp form for the loss.
- **Gradient checking in `float32`.** Do it in `float64`, with a step around `1e-5` and a **relative** error, `|a - n| / max(|a|, |n|, tiny)`. Check a handful of parameters, not all.
- **Gradient checking with ReLU** can mislead when a pre-activation is near zero; use a smooth activation (tanh) for the check.
- **The loss at initialisation.** For `C` balanced classes and small random weights, the cross-entropy should be about `ln C`. If it isn't, something is wrong before training even starts.
- **Overfit one batch.** A correct network can drive the loss on 16 examples to nearly zero. If it can't, don't train on the full dataset yet.
- **Forgetting `optimizer.zero_grad()`**; forgetting `model.eval()` and `torch.no_grad()` at validation time.
- **Not normalising inputs.** Raw MFCCs have wildly different scales across coefficients. Standardise with training statistics.
- **Learning rate.** Nearly every "my network doesn't learn" in this week is a learning rate off by 10x. Sweep it on a log scale.
- **Reading a loss curve.** Training loss up: learning rate too high (or a bug). Flat from the start: learning rate too low, dead activations, or a bug. Training loss down and validation loss up: overfitting.

## Assignment

Open [`assignment.ipynb`](assignment.ipynb). Keep [`notes.md`](notes.md) beside you while you work, and [`resources.md`](resources.md) for the readings.
