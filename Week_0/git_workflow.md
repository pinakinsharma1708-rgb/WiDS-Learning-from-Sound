# Git workflow: how you work and submit

You will use **two repositories** and keep them in **two separate folders**.

| | What it is | Who can see it | What you do with it |
|---|---|---|---|
| **Course repo** | The material: guides, notes, assignment notebooks | Public | Clone once. `git pull` every week to get new material. **Never edit it.** |
| **Your private repo** | Your own work and submissions | You and your mentor only | Everything you do goes here |

Because you never edit the course repo, pulling new weeks never causes conflicts.
Because your repo is private, nobody else sees your answers.

## Folder layout

```
~/wids/
├── course/    clone of the course repo
├── work/      clone of YOUR private repo   (this is what gets graded)
├── data/      datasets (Week 1); lives outside both repos
└── .venv/     your Python environment
```

On Windows, use WSL and keep all of this inside your Linux home folder (see the Week 0 README).

---

## One-time setup (do this in Week 0)

### 1. Tell Git who you are
```
git config --global user.name  "Your Name"
git config --global user.email "the-email-you-used-for-github@example.com"
git config --global init.defaultBranch main
```

### 2. Create an SSH key and give it to GitHub
```
ssh-keygen -t ed25519 -C "the-email-you-used-for-github@example.com"
```
Press Enter three times to accept the defaults. Then:
```
cat ~/.ssh/id_ed25519.pub
```
Copy the whole line it prints. On GitHub: your profile picture, then **Settings → SSH and GPG keys → New SSH key**, paste, save. Test:
```
ssh -T git@github.com
```
The first time it asks "Are you sure you want to continue connecting?". Type `yes`. You should see a message that begins "Hi <your-username>!".
**Never share the file `id_ed25519` (without `.pub`).** That is your private key.

### 3. Create your private repository
On GitHub: the **+** at the top right, **New repository**.
- Name: `wids-sound-<rollno>` in lowercase, for example `wids-sound-25b1218`
- Choose **Private**
- Tick **Add a README file**
- Create

### 4. Add your mentor as a collaborator
In your new repo: **Settings → Collaborators → Add people** and enter **`pinakinsharma1708-rgb`**. Your mentor will accept the invitation.

### 5. Clone your repo next to the course repo
```
cd ~/wids
git clone git@github.com:<your-github-username>/wids-sound-<rollno>.git work
```
(You already cloned `course` in the Week 0 README.)

### 6. Put the housekeeping files in your repo
```
cp ~/wids/course/.gitignore ~/wids/work/
cd ~/wids/work
printf '# Results\n\n| Week | Model | Dataset | Params | Val | Test (mean ± std) | Seeds | Notes |\n|---|---|---|---|---|---|---|---|\n' > results.md
git add .gitignore results.md
git commit -m "Add gitignore and empty results table"
git push
```

---

## Every week

Replace `N` with the week number.

### Start of the week
```
cd ~/wids/course
git pull                                  # downloads the new week's folder
cd ~/wids/work
git switch main
git pull
git switch -c week-N                      # new branch for this week's work
mkdir Week_N
cp ~/wids/course/Week_N/assignment.ipynb Week_N/
```

### While you work
Open `~/wids/work/Week_N/assignment.ipynb` and work **in your copy**. Save figures in `Week_N/figures/`.
Commit often, at least after every Part:
```
cd ~/wids/work
git status                                # what changed?
git add Week_N results.md
git commit -m "Week N: implement STFT, validated against librosa"
```
A commit message should say what changed and why. `update` and `final2` are not messages.

### Finishing the week
Run the notebook top to bottom first: **Kernel → Restart and Run All** (in Colab: **Runtime → Restart and run all**). Make sure there are no errors and the outputs are visible. Then:
```
git add Week_N results.md
git commit -m "Week N: final version"
git push -u origin week-N                 # sends your branch to GitHub

git switch main
git merge week-N
git push
git tag week-N-submit
git push origin week-N-submit
```
Last, message your mentor: "Week N submitted, tag `week-N-submit`."

> **Week 0 only:** instead of merging on your computer, open a **pull request** on GitHub from `week-0` into `main`, read the "Files changed" tab, click **Merge pull request**, then run `git switch main && git pull` and tag as above. Learn this once; it's how teams work.

If you want to fix something after tagging, make a new commit, and tell your mentor. Do not delete tags.

---

## What goes where in your private repo

```
work/
├── .gitignore
├── results.md              one running table, updated every week
├── Week_0/
│   ├── assignment.ipynb    your filled-in copy
│   ├── environment_report.txt
│   └── figures/
├── Week_1/ ... Week_4/     the same pattern
└── Week_5/
    ├── assignment.ipynb
    ├── report.md (or report.pdf)
    ├── slides.pdf
    └── figures/
```

## What not to commit
Data, cached features (`.npy`), model files (`.pt`), your `.venv`. The `.gitignore` handles these. If `git status` shows something huge, stop and ask.

## If something goes wrong

| Problem | What to do |
|---|---|
| `Permission denied (publickey)` | Your SSH key isn't added to GitHub. Redo step 2 and run `ssh -T git@github.com` |
| `git pull` in `course/` complains about local changes | You edited the course repo. Run `git restore .` there (this throws away your edits), then pull again |
| You committed a large file by mistake | Before pushing: `git rm --cached <file>`, add it to `.gitignore`, `git commit --amend`. After pushing: ask your mentor |
| You are on the wrong branch | `git status` tells you. `git switch <branch>` moves you |
| A merge says "conflict" | Don't panic and don't delete anything. Send your mentor the output of `git status` |
| You pushed to the wrong repository | Tell your mentor. Don't try to fix it by deleting things |
| Colab link died | Always download the `.ipynb` (File → Download) and commit that. The repo is the record, not the Colab link |

## Using Google Colab
You may work in Colab. Do the real work there if you like, but **the notebook you submit is the `.ipynb` file in your repo**. Download it from Colab (**File → Download → Download .ipynb**), put it in `~/wids/work/Week_N/`, and commit it. If you work on your laptop, nothing changes.
