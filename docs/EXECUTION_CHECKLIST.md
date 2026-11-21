# 🚀 MERGE EXECUTION CHECKLIST

## Pre-Merge Phase (Do This First!)

### Preparation
- [ ] Read CUSTOM_FEATURES.md (understand what you're keeping)
- [ ] Read MERGE_STRATEGY.md (understand the process)
- [ ] Backup your fork: `git branch backup-before-upstream-merge`
- [ ] Push backup: `git push origin backup-before-upstream-merge`
- [ ] Verify working directory is clean: `git status`

### Setup Remote
- [ ] Add upstream: `git remote add upstream git@github.com:FrancescoCeruti/linux-show-player.git`
- [ ] Verify remotes: `git remote -v`
- [ ] Fetch upstream: `git fetch upstream master`
- [ ] Review upstream changes: `git log --oneline origin/master..upstream/master | head -20`

---

## Merge Phase (The Actual Work)

### Start Merge
- [ ] Execute: `git merge upstream/master --no-commit --no-ff`
- [ ] Check status: `git status`
- [ ] Identify conflict files and types

### Resolve Conflicts (Follow This Order)

#### 1. Version File (ALWAYS YOURS)
```bash
git checkout --ours lisp/__init__.py
git add lisp/__init__.py
```
- [ ] Completed

#### 2. Configuration Files (MERGE CAREFULLY)
```bash
# Review these for conflicts
git diff lisp/default.json
# Edit manually to keep Jack + add upstream's new settings
git add lisp/default.json
```
- [ ] default.json resolved
- [ ] Other config files checked

#### 3. Core Features (MERGE WITH TESTING)
```bash
# Review and merge carefully
git diff lisp/core/plugins_manager.py
git diff lisp/backend/backend.py
# Decide: yours, theirs, or manual merge
git add lisp/core/plugins_manager.py
git add lisp/backend/backend.py
# (add other core files as needed)
```
- [ ] plugins_manager.py resolved
- [ ] backend.py resolved
- [ ] Other core files checked

#### 4. Translations (MERGE BOTH)
```bash
# Keep both upstream's new translations AND your improvements
git checkout --theirs lisp/i18n/
git add lisp/i18n/
# Then manually edit any conflicting .ts files to combine both
```
- [ ] lisp/i18n/ resolved

#### 5. Documentation (MERGE BOTH)
```bash
# Combine all documentation
git checkout --theirs docs/
git add docs/
# Manually edit to combine if needed
```
- [ ] docs/ resolved

#### 6. Dependencies (USE UPSTREAM)
```bash
# Use upstream's versions (they're more recent)
git checkout --theirs pyproject.toml poetry.lock
git add pyproject.toml poetry.lock
```
- [ ] pyproject.toml resolved
- [ ] poetry.lock resolved

#### 7. Other Files
```bash
# Check for remaining conflicts
git status
# Resolve any remaining files case-by-case
```
- [ ] All other conflicts resolved

### Verify Resolution
- [ ] `git status` shows NO "conflicted" files
- [ ] All changes are in "Changes to be committed"
- [ ] No "both added" or "both modified" markers

### Complete Merge
```bash
git commit -m "Merge upstream/master: integrate latest Francesco Ceruti improvements

- Keep custom version 10.6.5 for release identification
- Preserve Jack audio backend as default
- Maintain custom timecode sender implementation
- Keep enhanced plugin loader
- Merge upstream improvements in dependencies and UI
- Combine all documentation

Co-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>"
```
- [ ] Merge commit created successfully

---

## Testing Phase (CRITICAL!)

### Quick Smoke Test
```bash
cd /home/marini/linux-show-player_CUSTOM
python -m lisp.main -l debug 2>&1 | head -50
# Should see startup messages without crashes
# Press Ctrl+C to stop
```
- [ ] Application starts without crashes
- [ ] Debug output looks normal (no error tracebacks)

### Version Check
```bash
grep "__version_info__" lisp/__init__.py
# Should show: __version_info__ = (10, 6, 5)
```
- [ ] Version is 10.6.5 (your custom version)

### Audio Backend Check
```bash
grep -A2 "audio_backend" lisp/default.json
# Should show Jack as default
```
- [ ] Jack is configured as default audio backend

### Timecode Check
```bash
ls -la lisp/plugins/timecode/
# Should show timecode files exist
```
- [ ] Timecode plugin files exist
- [ ] No errors in timecode directory

### Plugin Loader Check
```bash
grep -n "try:" lisp/core/plugins_manager.py | head -3
# Should show try/except blocks for error handling
```
- [ ] Error handling is in place

### Dependencies Check
```bash
# Optional: reinstall dependencies if changed significantly
poetry install --no-root
# Or just check if poetry.lock is valid
poetry check
```
- [ ] Dependencies are valid
- [ ] No dependency conflicts

### Full Feature Checklist
```
[ ] Application starts
[ ] No crashes in startup
[ ] Version shows 10.6.5
[ ] Jack is default audio
[ ] Timecode plugin loads
[ ] All plugins load without errors
[ ] UI renders correctly
[ ] Can create a cue
[ ] Can edit a cue
[ ] Can save a project
[ ] Can load a project
[ ] Translations display correctly
[ ] Audio playback works (if tested)
```

---

## Push Phase (Final Step)

### Review What Will Be Pushed
```bash
git log --oneline origin/master..HEAD
# Should show 1 merge commit (and possibly your previous commits if any)

git diff origin/master..HEAD --stat | head -20
# Should show the changes being merged
```
- [ ] Merge commit is visible
- [ ] Changes look reasonable

### Push to Your Fork
```bash
git push origin master
```
- [ ] Push succeeds without errors
- [ ] No "rejected" messages

### Verify on GitHub
```
Navigate to: https://github.com/dariomarini1967/linux-show-player
- [ ] Merge commit appears at top of master branch
- [ ] Commit message is clear
- [ ] All changes are reflected
```

---

## Post-Merge Phase (Clean Up)

### Keep Backup Until Stable
- [ ] Keep `backup-before-upstream-merge` branch for 1-2 weeks
- [ ] Only delete after confirming everything works in production

### Schedule Next Merge
- [ ] Add calendar reminder: "Check upstream in 2 weeks"
- [ ] Next merge target: 4 weeks from now

### Document This Merge
- [ ] Update MERGE_STRATEGY.md with any lessons learned
- [ ] Note which files had the most conflicts
- [ ] Record any unexpected issues

### Version Bump (Optional)
If significant changes were merged:
```bash
# Decide: patch (10.6.5 → 10.6.6) or minor (10.6.5 → 10.7.0)
# Then in lisp/__init__.py:
__version_info__ = (10, 6, 6)  # or (10, 7, 0)

git add lisp/__init__.py
git commit -m "Bump version to 10.6.6 after upstream merge"
git push origin master
```
- [ ] Version bumped (if appropriate)
- [ ] Commit pushed

---

## 🆘 If You Get Stuck

### Stuck on Conflicts?
1. Use `git diff <filename>` to see the conflict markers
2. Open in VS Code: `code <filename>`
3. Use 3-way merge view: Cmd+K Cmd+D
4. After resolving: `git add <filename>`

### Need to Abort?
```bash
git merge --abort
# Returns to state before merge started (safe!)
```

### Need to Revert After Pushing?
```bash
# See your backup branch
git branch -v

# Reset to backup (loses merge)
git reset --hard backup-before-upstream-merge
git push origin master --force
```

---

## ✅ Success Indicators

Merge is successful when ALL of these are true:

✅ **git status** shows "On branch master, nothing to commit"
✅ **Application starts** without crashes  
✅ **Version is 10.6.5** (your custom version preserved)
✅ **Jack is default** audio backend  
✅ **Timecode loads** without errors
✅ **Plugins load** without errors
✅ **All features work** (audio, cues, controllers, etc.)
✅ **GitHub shows** merge commit in master history

---

## 📋 Troubleshooting Reference

| Problem | Solution |
|---------|----------|
| "fatal: refusing to merge unrelated histories" | Use `--allow-unrelated-histories` flag |
| App crashes after merge | Check git status, run `git diff HEAD~1 HEAD` |
| Lost custom features | Switch to `backup-before-upstream-merge` branch |
| Merge seems stuck | Run `git status` to see current state |
| Conflicts won't resolve | Use `git checkout --ours <file>` or `--theirs` |
| Forgot to fetch upstream | Run `git fetch upstream master` first |

---

## 📞 Quick Help Links

- **Merge in trouble?** Check MERGE_STRATEGY.md → "If Something Goes Wrong"
- **Don't know which file to keep?** Check CUSTOM_FEATURES.md → "Merge Strategy for Each Feature"
- **Conflict markers confusing?** Search: "git merge conflict markers" for visual guide

---

## 🎯 Ready to Start?

**Before executing:**
1. ✅ Have you read CUSTOM_FEATURES.md?
2. ✅ Have you read MERGE_STRATEGY.md?
3. ✅ Have you created your backup branch?
4. ✅ Have you verified your working directory is clean?

**If yes to all, execute these commands in order:**

```bash
cd /home/marini/linux-show-player_CUSTOM
git branch backup-before-upstream-merge
git push origin backup-before-upstream-merge
git remote add upstream git@github.com:FrancescoCeruti/linux-show-player.git
git fetch upstream master
git merge upstream/master --no-commit --no-ff
git status  # Then resolve conflicts following this checklist
```

**Good luck! This is reversible. 🚀**
