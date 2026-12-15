# Week 2 notes

## A network as a composition

For one hidden layer with `B` examples, input dimension `D`, hidden width `H`, classes `C`:

```
X : (B, D)
a1 = X  @ W1 + b1     W1 : (D, H)   b1 : (H,)
h1 = σ(a1)                           (B, H)
z  = h1 @ W2 + b2     W2 : (H, C)   b2 : (C,)
p  = softmax(z)                      (B, C)
L  = -(1/B) * sum_i log p[i, y_i]
```

## Softmax and cross-entropy

```
softmax(z)_k = exp(z_k) / sum_j exp(z_j)
stable form:   subtract max(z) from z first (result unchanged)
log-softmax:   z - logsumexp(z)
dL/dz = (p - Y) / B          Y one-hot, shape (B, C)
```

The loss at initialisation with near-zero weights is about `ln C`.

## Backprop in four lines

Starting from `dz = (p - Y) / B`:

```
dW2 = h1.T @ dz            db2 = dz.sum(axis=0)
dh1 = dz @ W2.T
da1 = dh1 * σ'(a1)         # ReLU: (a1 > 0);  tanh: 1 - h1**2
dW1 = X.T @ da1            db1 = da1.sum(axis=0)
```

Rule of thumb: **the gradient of anything has the same shape as that thing**. If it doesn't, you've made an error.

## Chain rule, generally

If `y = f(x)` and `L` depends on `y`, then `dL/dx = (dy/dx)ᵀ · dL/dy`. Each layer needs to know only its own local derivative and the gradient arriving from above. That's the whole algorithm.

## Gradient checking

```
numerical:  (L(θ + ε) - L(θ - ε)) / (2ε)         ε ≈ 1e-5, float64
relative error:  |g_analytic - g_numeric| / max(|g_analytic|, |g_numeric|, 1e-12)
```

Around `1e-7` or better: good. Around `1e-3`: almost certainly a bug.

## Optimisers

```
SGD:       θ ← θ - η g
Momentum:  v ← μ v + g;           θ ← θ - η v
Adam:      m ← β1 m + (1-β1) g
           v ← β2 v + (1-β2) g²
           m̂ = m / (1-β1^t),  v̂ = v / (1-β2^t)
           θ ← θ - η m̂ / (√v̂ + ε)
```

Typical: `β1 = 0.9, β2 = 0.999, ε = 1e-8`, `η = 1e-3`. Adam rescales each parameter's step by a running estimate of its gradient magnitude. This is why it is robust to badly scaled problems, and not why it always generalises best.

## Initialisation

For a layer with `fan_in` inputs, to keep signal variance steady:

- Xavier / Glorot (tanh, sigmoid): `Var(W) = 2 / (fan_in + fan_out)`
- He / Kaiming (ReLU): `Var(W) = 2 / fan_in`

Zero initialisation: every neuron in a layer gets identical gradients and stays identical. Symmetry never breaks.

## Reading a training run

| You see | Likely cause |
|---|---|
| loss goes to NaN | learning rate too high; log of zero; missing max-subtraction in softmax |
| loss flat from step 0 | learning rate far too low; dead ReLUs; bug in gradient flow; labels shuffled against inputs |
| train ↓, validation ↑ | overfitting: regularise, get more data, stop earlier |
| both high and converging | underfitting: bigger model, better features, train longer |
| validation noisy | small validation set, or learning rate too high |

## PyTorch mapping

| Your NumPy | PyTorch |
|---|---|
| `W`, `b` arrays | `nn.Parameter` inside `nn.Linear` |
| manual backward | `loss.backward()` fills `.grad` |
| your SGD step | `torch.optim.SGD(...).step()` |
| epoch loop | `for xb, yb in loader:` with `zero_grad → forward → loss → backward → step` |
| softmax + log + NLL | `nn.CrossEntropyLoss` takes **logits**, not probabilities |
