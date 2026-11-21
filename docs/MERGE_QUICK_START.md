# Quick Start: Execute the Merge (Step-by-Step)

## ⚠️ SAFETY FIRST - Create Backup Branches

```bash
cd /home/marini/linux-show-player_CUSTOM

# Create multiple backups
git branch backup/before-merge-$(date +%Y%m%d)
git branch backup/main-safety

echo "✅ Backups created. You can always return to these branches."
```

## Step 1: Fetch Latest Upstream

```bash
cd /home/marini/linux-show-player_CUSTOM

# Get latest changes from Francesco's repository
git fetch upstream master

# See what's new
git log --oneline -10 upstream/master
```

Expected output: Shows Francesco's latest commits

## Step 2: Review What You'll Gain

```bash
# Compare upstream with your current branch
git log --oneline HEAD..upstream/master

# See which files have changed in upstream
git diff --stat HEAD...upstream/master | sort -k3 -rn | head -20
```

Look for improvements in:
- Bug fixes
- Performance enhancements
- New features
- Updated dependencies

## Step 3: Execute the Merge

```bash
# Perform the merge (creates a merge commit)
git merge upstream/master --no-ff -m "Merge latest upstream improvements (keeping custom v10.x.x features)"
```

### If Merge Completes Successfully ✅

Proceed to **Step 4**.

### If Merge Has Conflicts ⚠️

Git will show which files have conflicts:
```bash
git status
```

For each conflicted file, see **Conflict Resolution Guide** below.

## Step 4: Verify the Merge

```bash
# Check merge commit
git log --oneline -5

# Verify your version is preserved
grep __version__ lisp/__init__.py
# Should show: __version_info__ = (10, 6, 5)

# Check key files are intact
ls lisp/backend/
ls lisp/plugins/controller/
```

## Step 5: Test the Application

```bash
cd /home/marini/linux-show-player_CUSTOM

# Install/update dependencies
poetry install

# Run the application to verify it starts
python -m lisp.main -l info &

# Press Ctrl+C to stop after verification
```

## Step 6: Push to Your Repository

```bash
# Push the merge to your fork
git push origin master

# Verify on GitHub (optional - check your GitHub fork)
echo "Check: https://github.com/dariomarini1967/linux-show-player/commits/master"
```

---

## 🔧 Conflict Resolution Guide

### If You Get Merge Conflicts

```bash
# See which files have conflicts
git status | grep "both"

# View a specific conflict
git diff lisp/core/plugins_manager.py
```

### Understanding Conflict Markers

```
<<<<<<< HEAD
# Your code (from dariomarini1967's fork)
__version_info__ = (10, 6, 5)
=======
# Their code (from upstream/master)
__version_info__ = (0, 6, 5)
>>>>>>> upstream/master
```

### Common Conflicts & Solutions

#### 1. **Version File** (`lisp/__init__.py`)
**Keep YOUR version:**
```python
__version_info__ = (10, 6, 5)  # Keep this
# Remove upstream's (0, 6, 5)
```

#### 2. **Poetry/Dependencies** (`poetry.lock`, `pyproject.toml`)
**Use UPSTREAM version:**
```bash
git checkout --theirs pyproject.toml poetry.lock
git add pyproject.toml poetry.lock
```

#### 3. **Translation Files** (`lisp/i18n/ts/en/*.ts`)
**Merge BOTH versions:**
- Remove conflict markers
- Keep all strings from both versions
- Example:
  ```xml
  <!-- Keep all translation entries, remove <<<< ==== >>>> -->
  ```

#### 4. **Documentation** (`docs/user/`)
**Merge BOTH carefully:**
- Review both versions
- Take better explanations
- Combine examples if both are useful

### Generic Conflict Resolution

```bash
# For each conflicted file:

# 1. Open in editor and manually resolve
nano lisp/core/plugins_manager.py

# 2. After editing, mark as resolved
git add lisp/core/plugins_manager.py

# 3. After ALL conflicts resolved
git status  # Should show no conflicts

# 4. Complete the merge
git commit -m "Resolve merge conflicts: integrate upstream while preserving custom features"
```

### If Conflicts Are Too Complex

**Abort and try again:**
```bash
# Cancel the merge
git merge --abort

# Try rebasing instead (creates different conflict points)
git rebase upstream/master
# Resolve conflicts as they appear during rebase
# Then: git rebase --continue
```

---

## ✅ Verification Checklist

After merge is complete:

```bash
□ git status shows "nothing to commit"
□ grep __version__ lisp/__init__.py shows (10, 6, 5)
□ poetry install completes without errors
□ python -m lisp.main -l info starts without errors
□ custom icons display (if added)
□ Jack audio still appears as default
□ Pipeline editor enhancements work
□ git log -20 shows your merge commit
```

---

## 🚀 Push to GitHub

```bash
# Push merged code to your fork
git push origin master

# Verify on web
echo "Visit: https://github.com/dariomarini1967/linux-show-player"

# See the merge commit
git log --oneline -1
# Should show: "Merge latest upstream improvements..."
```

---

## 📋 What to Do If Something Goes Wrong

### Merge Hasn't Completed Yet

```bash
# Cancel and start over
git merge --abort
git reset --hard HEAD
```

### Merge Completed but Tests Fail

```bash
# Option 1: Keep the merge but fix the issue
# Edit the broken file
nano <broken-file>
git add <broken-file>
git commit --amend  # Update merge commit

# Option 2: Revert the entire merge
git reset --hard HEAD~1  # Go back one commit
```

### Need to Go Back to Before Merge

```bash
# Return to your backup branch
git checkout backup/before-merge-$(date +%Y%m%d)

# Or reset to before the merge
git log --oneline -20  # Find the commit before merge
git reset --hard <commit-hash>
```

---

## 📊 Expected Outcomes

### Best Case ✨
- Merge completes automatically
- No conflicts
- All tests pass
- Upstream improvements integrated cleanly

### Likely Case 🎯
- Minor conflicts in translation files
- One or two files need manual review
- Completed in under 30 minutes
- Result: Better app with your custom features

### Worst Case (Unlikely) ⚠️
- Multiple conflicts in core files
- Requires careful manual review
- May take 1-2 hours to resolve
- **Abort anytime if too complex, keep backup branch**

---

## 🎓 Learning Resources

### Git Merge Documentation
```bash
man git merge
man git rebase
man git diff
```

### Useful Git Commands for This

```bash
# See what changed from common ancestor
git diff ...upstream/master

# Visualize branches
git log --oneline --graph --all -20

# See who changed what
git blame lisp/__init__.py

# Show specific commit
git show <commit-hash>
```

---

## 🔄 Future Updates

After this merge, monthly maintenance:

```bash
# Monthly routine:
git fetch upstream master
git log --oneline upstream/master..HEAD  # What's new?
git merge upstream/master                 # Integrate latest
git push origin master                    # Push to your fork
```

---

## 📞 Need Help?

If you encounter issues:

1. **Check the MERGE_STRATEGY.md** for detailed explanations
2. **Review conflict markers** carefully
3. **Test after each major change**
4. **Use backup branches** to recover
5. **Git documentation**: https://git-scm.com/doc

---

**You've got this! 🎉**

Your custom fork is well-maintained and ready for smooth upstream integration.
