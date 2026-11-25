# Week 0 notes

## Git, the short version

```
git status                       # what changed?
git add <file>                   # stage this
git commit -m "what and why"     # snapshot
git log --oneline --graph --all  # see the shape of history
git switch -c week-1             # new branch, and move to it
git switch main                  # move back
git diff                         # unstaged changes
git diff --staged                # staged changes
git restore <file>               # discard changes in a file (careful)
git restore --staged <file>      # unstage
git commit --amend               # rewrite the last commit (only before pushing)
git revert <commit>              # undo a commit by adding a new one (safe after pushing)
git fetch                        # download, do not merge
git pull                         # fetch and merge
git push -u origin week-1        # push a new branch
```

Rules of thumb: commit small and often; one idea per commit; never rewrite history that
others may have pulled; if you are unsure, `git status` and `git log` first.

## What a "good" commit message looks like

Bad: `update`, `fix`, `final`, `final2`.
Good: `Add framing function, verify against manual indexing on a 1 s tone`.

## NumPy thinking

- Every array has a **shape**, a **dtype** and (usually) an obvious meaning for each axis. Write the meaning in a comment: `# (n_clips, n_mels, n_frames)`.
- Broadcasting aligns shapes from the **right**. A `(1000, 40)` array minus a `(40,)` array works; minus a `(1000,)` array does not, until you make it `(1000, 1)`.
- `axis=0` collapses rows (operates down columns); `axis=1` collapses columns. When unsure, print the shape of the result.
- Use `keepdims=True` when you want to subtract a mean you just computed.
- A copy is not a view. Slices are views. Modify a slice and you modify the original.
- Prefer one clear vectorised line to a loop. Prefer a clear loop to an unreadable one-liner.

## Audio vocabulary you need now

| Term | Meaning |
|---|---|
| Sampling rate `fs` | samples per second (Hz). 16 kHz: 16,000 numbers describe one second |
| Nyquist frequency | `fs / 2`, the highest frequency that can be represented |
| Amplitude | the sample value; for float audio, conventionally in [-1, 1] |
| Mono / stereo | one channel / two channels. Stereo arrays have an extra axis |
| Frame | a short slice of the signal (for example 25 ms), treated as roughly stationary |
| Hop | how far you move the window between frames (for example 10 ms) |
| RMS / energy | `sqrt(mean(x**2))` / `sum(x**2)` over a frame |

Number of samples in a frame: `int(fs * frame_ms / 1000)`. For 16 kHz and 25 ms: 400. For a 10 ms hop: 160.

## Number of frames

If a signal has `N` samples, frame length `L`, hop `H`, and you only keep complete frames:

```
n_frames = 1 + (N - L) // H
```

You will meet padding and centring conventions next week; for now, check your arithmetic on a tiny example by hand.
