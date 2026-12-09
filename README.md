## Before you start — every session

You work on the class VS Code server, in your own clone of this repo.
Your userid shows up in your repo name, your clone URL, and your filenames
via `$(whoami)`: `whoami` prints your userid, and `$(whoami)` inserts it
automatically. If the folder is missing, re-clone it — your lesson has the
exact URL, always ending in `_student.git`.

**Pull before work, every session** — it gets any changes I pushed to your
repo since last class:

```bash
cd ~/compmath-u3-stats-lab
git config pull.rebase false
git pull
```

- `git config pull.rebase false` tells git how to combine work; run it once,
  it is not an error if you already ran it.
- If the pull prints `Already up to date.` you have everything.
- **Asked for a username/password?** GitHub username plus Personal Access
  Token (PAT) — never your GitHub password.

---

# The Privacy-Aware Stats Dashboard — Unit 3 Project Lab Starter

This repo is yours for the project lab series. Each lab adds one file and
nothing gets renamed, so by the last lab this folder holds the whole dashboard.
The lesson linked in the Google Classroom assignment is the authority for every
function, every number and the turn-in. This README is the repo map plus the
contract each file has to meet.

## What's here

- `stats_engine.py` — **you create this in L14**. The engine: `load`, `mean`,
  `median`, `percentile`, `stdev`, `five_number`, `numeric`, `summarise`,
  `group_summary`, and `test_engine` to check them.
- `privacy_filter.py` — **you create this in L15**. The gate that decides what
  may be published. It imports from `stats_engine.py`.
- `dashboard.py` — **you create this in L17**. The chart layer, importing both
  files above. L17 also turns in `dashboard.png`.
- `data/u3_project_dataset.csv` — 120 members, 10 columns: a `#` comment line,
  then the real header, then the rows. It carries names, zips and signup dates
  on purpose — the L12 anonymization pass comes before anything is published.
- `data/` — the other four Unit 3 datasets. `data/README.md` says which lesson
  uses which file.
- `README.md` — this file.
- `self_check.py` + `journal_check.yml` — CI progress meter (never pass/fail).
- `.github/workflows/grade.yml` — runs the meter on every push.

## Creating a file and opening it

You work in the code-server editor. From the repo root:

```bash
touch stats_engine.py
code stats_engine.py
```

`touch` makes the empty file so the editor has something to open; `code` opens
it in the editor pane. `code` not found? Use `code-server stats_engine.py`. No
pane either way? In the Explorer on the left, right-click a blank area →
**New File**.

Create these files at the **repo root**, never inside `data/`. The loader's
relative path `data/u3_project_dataset.csv` only resolves from the root, so a
file made inside `data/` dies with `FileNotFoundError`. If a tab reads
`data/stats_engine.py`: `rm data/stats_engine.py`, then `cd ..`, `pwd`, and
create it again.

## L14 contract — the stats engine

`stats_engine.py` has to:

- define the ten names above — each one a list-in / number-out function with no
  file reads and no prints inside it
- run `python3 stats_engine.py` from the repo root and print the summary block
  for `Age`, `Monthly_Visits` and `Spend_USD`, starting with the header line
  `120 members, 10 columns`
- pass its own `test_engine()` assertions and print `all engine tests passed`
- demo only under `if __name__ == "__main__":` — importing the file must not
  run the tests

`python3` not found? Use `python`. No pandas, no numpy, and no
`statistics.quantiles` — the point is that you write the formulas.

## Save and push

```bash
git add stats_engine.py
git commit -m "U3 L14 stats engine: load, summarise, group, with assertions"
git push -u origin u3-dashboard
```

The first push of a new branch needs `-u origin <branch>`; without it git says
`fatal: The current branch u3-dashboard has no upstream branch`. After that,
plain `git push` is enough.

**Turn in:** screenshot the push confirmation line and submit it to the
assignment in Google Classroom.

## Check your progress

```bash
python3 self_check.py
```

This is a progress meter, not a pass/fail grade. No journal is assigned in this
lab series, so it reports that no journal checks are configured and exits
clean. Your push always succeeds regardless of the meter.
