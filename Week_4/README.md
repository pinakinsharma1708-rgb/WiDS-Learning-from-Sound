# Week 4: Sequences, attention and transfer learning

**Budget:** 10 to 12 hours. **Needs:** your Week 3 pipeline and best CNN.

Convolutions assume locality: what matters is near what else. Audio has structure at a longer range as well:
the order of phonemes in a word, a dog's bark repeating, a siren's rising and falling. This week you meet two ways to model
that, recurrence and self-attention, and then look at the idea that quietly dominates modern practice,
**starting from a model that has already learned something** rather than from random weights.

You will build attention from scratch before using a library's version, because "multi-head attention" is just matrix
multiplication once you've seen it, and unpleasant mystery until you have.

---

## What you should understand by the end

- [ ] How an RNN processes a sequence, and why vanishing gradients make plain RNNs hard to train
- [ ] What the gates in a GRU or LSTM are for
- [ ] How to turn per-frame outputs into one clip-level prediction (last state, mean pooling, attention pooling) and the consequences of each
- [ ] What a CRNN is, and why a convolutional front-end followed by a recurrent layer is a natural design for spectrograms
- [ ] Scaled dot-product attention: queries, keys, values, the `√d_k`, the softmax over keys
- [ ] Multi-head attention, positional information, residual connections and layer normalisation: the pieces of a Transformer encoder block
- [ ] Why Transformers typically need more data than CNNs, and what that implies for ESC-50
- [ ] Transfer learning: features from pretraining, frozen versus fine-tuned layers, linear probing, why it helps most when data is scarce
- [ ] How to run a data-efficiency experiment

---

## Suggested order

### Part A: recurrent models (about 3 hours)
Read colah's LSTM post and Karpathy's RNN post. Implement a GRU classifier over log-mel frames. Try three ways to pool over time.

### Part B: attention from scratch (about 4 hours)
Implement scaled dot-product attention and multi-head attention in PyTorch tensors. Test them against `torch.nn.functional.scaled_dot_product_attention`.
Build a small Transformer encoder for 1-second clips.

### Part C: transfer learning (about 4 hours)
Take a model pretrained on something else (images, or raw speech), adapt it to your tasks, and measure how much the pretraining helps as the amount of training data changes.

---

## Resources

Everything for this week is in [`resources.md`](resources.md), marked **Core** (expected) or **Go deeper** (optional).

---

## Things that will trip you up

- **Padding in RNNs.** Mean-pooling across time must ignore padded frames. For fixed one-second clips this barely matters; for variable-length ESC-50 clips you may need masks.
- **Exploding gradients.** Use gradient clipping (`clip_grad_norm_`) with recurrent models.
- **Attention shapes.** Write `(batch, heads, tokens, d_head)` in comments. Transposes are where the bugs live.
- **Masking and the softmax axis.** Softmax is over the *keys* (the last axis of the score matrix).
- **No position information.** A Transformer without positional encodings treats the sequence as an unordered set. Run the ablation to see how much it matters for your task.
- **Too-big Transformers on small data.** Without large-scale pretraining, small Transformers often lose to small CNNs on tens of thousands of clips. That is not a bug in your code, it's the finding.
- **Pretrained image models expect 3 channels** and ImageNet-style normalisation. Either repeat the log-mel across three channels or replace the first convolution, and say which.
- **Fine-tuning learning rates.** The pretrained layers want a learning rate 10 to 100 times smaller than a freshly initialised head. Use parameter groups.
- **Compute.** Embedding extraction from a large pretrained model on CPU is slow. Do it **once**, cache the embeddings to disk, and run your experiments on the cache. For Speech Commands, use a stratified subset (say 200 clips per word) for the transfer experiments, and state that in your results.
- **Unequal comparisons.** A pretrained ResNet-18 has about 11M parameters; your CNN has 100k. If the pretrained model wins, say how much of that is parameter count rather than pretraining. A parameter-matched baseline helps.
- **Frozen BatchNorm.** When you freeze a pretrained network, decide deliberately what to do with batch-norm statistics (`eval()` mode for frozen layers).

## Assignment

Open [`assignment.ipynb`](assignment.ipynb). Keep [`notes.md`](notes.md) beside you while you work, and [`resources.md`](resources.md) for the readings.
