# Git & CI/CD Training Guide

## The mental model

| Concept | What it is | Use it when |
|---|---|---|
| **Commit** | A saved snapshot with a message | Every small, logical change |
| **Branch** | A parallel line of work | *Every* change. Never work directly on `main` |
| **Pull request (PR)** | A request to merge a branch, with review and checks | Every change going into `main` |
| **Fork** | Your own copy of someone else's repo | You *don't* have write access (open source, other teams) |
| **CI** | Automated tests run on every push/PR | Always: it's the safety net |
| **CD** | Automated release/deploy after merge | Once CI is trusted |

**Branch vs fork:** on your own repo or a team repo you can write to, use
**branches**. Forks are only for contributing to repos you can't push to.

## The daily loop

```bash
git switch main && git pull          # 1. start from latest main
git switch -c feature/short-name     # 2. branch
# ...edit, test...
git add -p && git commit -m "Add X"  # 3. small commits
git push -u origin feature/short-name
# 4. open PR on GitHub -> CI runs -> review -> merge
git switch main && git pull          # 5. sync, delete the old branch
git branch -d feature/short-name
```

## Branch naming

`feature/…` new behaviour · `fix/…` bug fix · `docs/…` docs · `chore/…` tooling.

## Commit messages

Imperative, short, explain *why*: `Reject blank task titles`, not `fixed stuff`.

## Exercises (do them in order)

1. **Feature via PR.** Add a `done <number>` command (core function + test + CLI).
   Branch `feature/mark-done` → PR → watch CI go green → merge.
2. **Break CI on purpose.** Branch `fix/practice-failure`, make a test fail,
   push, open a PR and see the red ✗. Fix it, push again, watch it go green.
3. **Branch protection.** GitHub → Settings → Branches → require a PR and the
   `test` check before merging into `main`. Now `main` can't be broken.
4. **Merge conflict.** Make two branches that edit the same line, merge one,
   then resolve the conflict in the other.
5. **Fork flow.** From a second GitHub account (or a friend's repo) fork,
   clone, branch, PR back, as an outside contributor would.
6. **Release.** Tag `v0.1.0`, create a GitHub Release. Then add a workflow
   that runs on tags (that's CD).
7. **Undo things.** Practise `git restore`, `git revert`, `git reset`
   (on local-only commits) and `git reflog`.
