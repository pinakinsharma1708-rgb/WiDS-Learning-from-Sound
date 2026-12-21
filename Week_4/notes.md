# Week 4 notes

## Recurrent networks

Hidden state `h_t = f(W_x x_t + W_h h_{t-1} + b)`. Backpropagating through `T` steps multiplies by `W_h` roughly `T` times: the gradient shrinks or grows exponentially (vanishing or exploding). Gradient clipping handles explosion; gating handles vanishing.

**GRU**, informally: an *update gate* `z_t` decides how much of the old state to keep; a *reset gate* `r_t` decides how much of the old state to use when proposing a new one.

```
z = σ(W_z [h_{t-1}, x_t])
r = σ(W_r [h_{t-1}, x_t])
h̃ = tanh(W [r ⊙ h_{t-1}, x_t])
h_t = (1 - z) ⊙ h_{t-1} + z ⊙ h̃
```

The additive path in the last line is what lets gradients survive many steps.

**Reading out a clip-level prediction:** last state (biased to the end of the clip); mean/max pooling (position-insensitive); attention pooling `α_t = softmax(v·tanh(W h_t))`, `out = Σ α_t h_t` (learned, inspectable).

## CRNN

Convolutions over (time, frequency) learn local patterns and reduce the frequency axis; a GRU over time then models how those patterns are ordered. Typical: 3 conv blocks that pool along frequency only (keep time resolution), flatten channels × frequency into features per frame, then a bidirectional GRU.

## Attention

For queries `Q ∈ R^{n×d_k}`, keys `K ∈ R^{m×d_k}`, values `V ∈ R^{m×d_v}`:

```
Attention(Q, K, V) = softmax( Q Kᵀ / √d_k ) V
```

- Each query produces a weighted average of the values; the weights come from query–key similarity.
- Dividing by `√d_k` keeps the dot products' variance near 1 so the softmax doesn't saturate. (If entries of `q, k` have unit variance, `q·k` has variance `d_k`.)
- **Self-attention:** `Q, K, V` are all linear projections of the same sequence.
- **Multi-head:** split the width into `h` heads, attend separately, concatenate, project. Each head can look for a different kind of relationship.

```
x : (B, T, D)
Q, K, V = x Wq, x Wk, x Wv            each (B, T, D) → reshape (B, h, T, D/h)
scores = Q @ K.transpose(-2, -1) / sqrt(D/h)      (B, h, T, T)
weights = softmax(scores, dim=-1)
out = weights @ V                                  (B, h, T, D/h) → (B, T, D)
```

Cost grows as `T²` with sequence length. A 1 s clip at a 10 ms hop is only 100 frames; patching reduces it further.

## Encoder block

```
x = x + Attention(LayerNorm(x))        # pre-norm variant
x = x + MLP(LayerNorm(x))
```

Residual connections let gradients bypass sublayers; layer norm stabilises training. **Positional encoding** (sinusoidal or learned) is added to the input embeddings, since attention alone is permutation-invariant.

## Why Transformers want more data

A CNN has built-in assumptions (locality, translation equivariance), which help when data is scarce. A Transformer assumes almost nothing, so must learn those regularities from data. Very large pretraining sets are what make Transformers shine; on small datasets, a CNN is usually the better bet unless you start from a pretrained model.

## Transfer learning, in practice

| Approach | Trainable | Use when |
|---|---|---|
| Linear probe on frozen features | head only | very little data; quick test of feature quality |
| Fine-tune last block(s) + head | top of the network | small data, moderately related task |
| Full fine-tune with small LR | everything | more data, or when source and target differ |
| Train from scratch | everything, random init | lots of data; very different domain |

A log-mel spectrogram is not a photograph, but low-level features (edges, blobs, textures) still transfer surprisingly well. For speech models pretrained on raw audio, the best layer to pool from is often in the middle of the network, not the last.

Parameter groups in PyTorch:

```
optimizer = torch.optim.AdamW([
    {"params": backbone.parameters(), "lr": 1e-4},
    {"params": head.parameters(),     "lr": 1e-3},
])
```

## A data-efficiency experiment

Vary the training-set size, keep validation/test fixed, repeat across seeds, plot score versus size with error bars. The *gap between curves at small sizes* is what pretraining buys; the *gap at full size* shows whether it still matters when data is plentiful.
