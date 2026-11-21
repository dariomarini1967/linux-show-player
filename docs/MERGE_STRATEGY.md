# Linux Show Player: Merge Strategy with Upstream

## Current Status

✅ **Good News**: Your setup is already well-organized!

- You have both `origin` (your fork) and `upstream` (Francesco Ceruti's repo) remotes configured
- Your custom changes are built on top of upstream commits
- The repositories share a common history

## Your Customizations

Your fork includes these key modifications:

### Version Management
- **Version bumped to 10.x.x** (instead of 0.6.5) to identify your custom build
- Located in `lisp/__init__.py`

### Core Features Added
1. **Jack as Default Audio Output** (`default.json`)
2. **Enhanced Pipeline Editor** (`lisp/backend/`)
3. **Custom ArtTimeCode Sender** (replacing OLA plugin)
4. **Defensive Plugin Loader Fixes**
5. **Network Plugin Disabled** in custom configuration

### UI/Documentation Updates
- Updated installation docs
- Modified cue documentation
- Enhanced i18n translations (action_cues, controller, osc, timecode, etc.)
- Added custom GitHub/Copilot instructions

### Minor Enhancements
- Added cue icons (#365)
- Improved pipeline editor UI
- Added `.vscode/launch.json` for debugging

## Merge Strategy: 3-Step Approach

### Step 1: Fetch Latest Upstream Changes

```bash
cd /home/marini/linux-show-player_CUSTOM
git fetch upstream master
```

This pulls Francesco's latest improvements without modifying your code.

### Step 2: Review Upstream Changes

Before merging, understand what changed:

```bash
# See what's new in upstream
git log --oneline upstream/master..HEAD

# Review changes by category
git diff --stat upstream/master...HEAD | sort

# See specific files that changed
git diff upstream/master HEAD -- <filename>
```

### Step 3: Merge Upstream (Two Options)

#### **Option A: Clean Merge (Recommended)**

Best if you want to preserve history clearly:

```bash
cd /home/marini/linux-show-player_CUSTOM

# Merge upstream while keeping your commits visible
git merge upstream/master --no-ff

# This creates a merge commit that shows the integration point
```

#### **Option B: Rebase (Cleaner History)**

Best if you want a linear history:

```bash
cd /home/marini/linux-show-player_CUSTOM

# Rebase your changes on top of latest upstream
git rebase upstream/master

# Note: This rewrites history, only do if you're the sole contributor
```

## Conflict Resolution Strategy

If merge conflicts occur, prioritize as follows:

### HIGH PRIORITY (Keep Your Changes)
- `lisp/__init__.py` - Your version number (10.x.x)
- `default.json` - Your audio defaults
- `lisp/plugins/controller/` - Your controller enhancements
- Any custom pipeline editor files

### MEDIUM PRIORITY (Merge Carefully)
- i18n/translation files - Merge both upstream strings + your updates
- Documentation files - Review both versions, merge manually
- Plugin files - Merge upstream fixes while keeping your features

### LOW PRIORITY (Use Upstream)
- Poetry/dependencies - Use upstream's latest versions
- Build scripts - Use upstream's latest Flatpak improvements
- CI/CD configuration - Use upstream's latest

## Detailed Merge Instructions

### Step 1: Create a Backup Branch

```bash
cd /home/marini/linux-show-player_CUSTOM

# Create a safety backup
git branch backup/before-upstream-merge
git branch backup/before-upstream-merge-2  # Extra backup

echo "Backup created at: $(git rev-parse --short HEAD)"
```

### Step 2: Fetch Upstream

```bash
git fetch upstream master
git log --oneline -15 upstream/master
```

### Step 3: Start the Merge

```bash
# Option A: Merge with explicit merge commit
git merge upstream/master -m "Merge latest upstream improvements while keeping custom features"

# Option B: Merge with no fast-forward
git merge --no-ff upstream/master
```

### Step 4: Handle Conflicts (If Any)

```bash
# See conflict status
git status

# View conflicts in a file
git diff lisp/core/plugins_manager.py

# Resolve conflicts manually:
# 1. Open conflicting files in your editor
# 2. Keep sections marked with <<<<<<< HEAD (your version)
# 3. Integrate upstream changes marked with >>>>>>>>
# 4. Remove conflict markers
# 5. Test the code

# Mark as resolved
git add <resolved-file>

# Complete the merge
git commit -m "Resolve merge conflicts: keep custom version while integrating upstream improvements"
```

### Step 5: Verify Integration

```bash
# Check that everything compiles
python -m py_compile lisp/**/*.py 2>&1 | head -20

# Verify version
grep __version__ lisp/__init__.py

# Review final merge commit
git log --oneline -5
git show HEAD --stat
```

### Step 6: Push to Your Fork

```bash
# Push the merge to your origin
git push origin master

# Optionally update upstream tracking
git push -u origin master
```

## Conflict Resolution - Common Files

### `lisp/i18n/ts/en/*.ts` (Translation Files)
```
Choose: Keep both
Action: Merge upstream strings + keep your additions
```

### `poetry.lock`
```
Choose: Upstream version
Action: Use upstream's latest dependencies, then:
  poetry install  # Verify it works
```

### `docs/user/*/` (Documentation)
```
Choose: Manual merge
Action: Review both versions, combine improvements
```

### `lisp/__init__.py`
```
Choose: Keep YOUR version number (10.6.5)
Action: 
  - Keep your __version_info__ = (10, 6, 5)
  - Accept any other upstream changes
```

## Testing After Merge

```bash
# 1. Install dependencies
cd /home/marini/linux-show-player_CUSTOM
poetry install

# 2. Run the application
python -m lisp.main -l info

# 3. Verify key features
# - Check that Jack is still default audio output
# - Verify pipeline editor enhancements work
# - Test ArtTimeCode sender
# - Check that custom icons display

# 4. Run any existing tests
# poetry run pytest (if tests exist)
```

## Workflow Going Forward

After this merge, follow this pattern for future updates:

```bash
# Monthly or as needed:
git fetch upstream master

# Review what changed
git log --oneline upstream/master..HEAD

# Merge upstream
git merge upstream/master

# Resolve conflicts (if any)
# Test thoroughly
# Push to your fork
git push origin master
```

## If Something Goes Wrong

### Abort a Merge in Progress
```bash
git merge --abort
```

### Revert a Completed Merge
```bash
git reset --hard <commit-before-merge>
# Then find that commit with: git log --oneline -20
```

### Switch to Your Backup Branch
```bash
git checkout backup/before-upstream-merge
```

## Best Practices Going Forward

1. **Regular Merges**: Merge upstream every 2-4 weeks to avoid massive conflicts
2. **Document Changes**: Keep track of your customizations in a file like `CUSTOM_CHANGES.md`
3. **Tag Releases**: Tag your custom versions (10.6.5, 10.6.6, etc.)
4. **Maintain Separation**: Keep your version number at 10.x.x to distinguish your build
5. **Monitor Upstream**: Watch Francesco's repo for important updates

## Summary

Your custom fork is in **excellent shape** for integration:
- ✅ Both remotes configured
- ✅ Clear customization separation (version 10.x.x)
- ✅ No breaking conflicts expected
- ✅ Well-documented changes

**Recommended Action**: Perform a clean merge (Option A) to integrate upstream improvements while keeping your custom features clearly visible in the history.

