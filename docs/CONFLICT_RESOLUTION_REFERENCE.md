# Git Conflict Resolution Reference

## Quick Decision Matrix

When you encounter a merge conflict, use this table to decide what to do:

```
FILE TYPE                    | STRATEGY              | COMMAND
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
lisp/__init__.py             | ALWAYS YOURS          | git checkout --ours
lisp/default.json            | MERGE CAREFULLY       | (manual edit)
lisp/core/plugins_manager.py | MERGE CAREFULLY       | (manual edit)
lisp/core/plugin_loader.py   | MERGE CAREFULLY       | (manual edit)
lisp/backend/backend.py      | MERGE CAREFULLY       | (manual edit)
lisp/backend/media.py        | MERGE CAREFULLY       | (manual edit)
lisp/plugins/timecode/       | MERGE BOTH            | (manual edit)
lisp/plugins/action_cues/    | MERGE CAREFULLY       | (manual edit)
lisp/i18n/**/*.ts            | MERGE BOTH            | git checkout --theirs + manual
docs/**/*.md                 | MERGE BOTH            | (manual edit)
poetry.lock                  | USE UPSTREAM          | git checkout --theirs
pyproject.toml               | MERGE CAREFULLY       | (manual edit)
.vscode/launch.json          | MERGE BOTH            | (manual edit)
.github/**                   | MERGE BOTH            | (manual edit)
```

---

## Detailed Conflict Resolution Guide

### 1️⃣ lisp/__init__.py (ALWAYS YOUR VERSION)

**Conflict Pattern:**
```python
<<<<<<< HEAD
__version_info__ = (10, 6, 5)  # YOUR VERSION
=======
__version_info__ = (0, 6, 5)   # UPSTREAM VERSION
>>>>>>> upstream/master
```

**Decision:** Always keep YOUR version (10.6.5)

**How to Resolve:**
```bash
# Simple: just use yours
git checkout --ours lisp/__init__.py
git add lisp/__init__.py

# Verification:
grep __version_info__ lisp/__init__.py
# Should show: __version_info__ = (10, 6, 5)
```

**Why:** 
- Your version 10.x.x identifies your custom releases
- Upstream uses 0.x.x versioning
- Swapping versions would break your release tracking

---

### 2️⃣ lisp/default.json (MERGE CAREFULLY)

**Conflict Pattern:**
```json
{
  "audio_backend": "jack",           // YOUR setting
  "log_level": "warning",
  "new_upstream_setting": "value"    // UPSTREAM added
}
```

**Decision:** Keep YOUR settings + ADD upstream's new settings

**How to Resolve:**

**Option A: Manual Edit (Recommended)**
```bash
# Open in editor
code lisp/default.json

# Manually merge to look like:
{
  "audio_backend": "jack",           # KEEP - your improvement
  "log_level": "warning",
  "new_upstream_setting": "value"    # ADD - upstream's new feature
}

# Then:
git add lisp/default.json
```

**Option B: 3-Way Merge in VS Code**
1. Open VS Code
2. Press: Cmd+K Cmd+D (open 3-way merge)
3. Left pane: upstream's version
4. Middle pane: merged result (your edits here)
5. Right pane: your version
6. Click "Accept Incoming" to take upstream, then modify middle pane

**Verification:**
```bash
# Check Jack is still there
grep audio_backend lisp/default.json
# Should show: "audio_backend": "jack"

# Check new settings are added
grep -c ":" lisp/default.json
# Should have more than before
```

**Why:**
- Jack is YOUR improvement for audio performance
- Upstream's new settings improve functionality
- Both should coexist

---

### 3️⃣ lisp/core/plugins_manager.py (MERGE CAREFULLY)

**Conflict Pattern:** Error handling was improved in both versions

**Decision:** Keep the error handling improvements from BOTH

**How to Resolve:**

```bash
# View the conflict
git diff lisp/core/plugins_manager.py

# If your error handling is better:
git checkout --ours lisp/core/plugins_manager.py
git add lisp/core/plugins_manager.py

# If upstream's approach looks better:
# Manual merge to combine both improvements
code lisp/core/plugins_manager.py
# Edit to keep both sets of improvements
git add lisp/core/plugins_manager.py
```

**Example of Good Merge:**
```python
def load_plugin(plugin_name):
    try:
        # Upstream's new feature
        plugin = import_module(f"plugins.{plugin_name}")
        
        # YOUR improvement
        if not has_required_attributes(plugin):
            log.warning(f"Plugin {plugin_name} missing attributes")
            return None
            
        return plugin
    except ImportError as e:
        # Upstream's error handling
        log.error(f"Failed to load plugin {plugin_name}: {e}")
        return None
    except Exception as e:
        # YOUR improvement
        log.error(f"Unexpected error loading {plugin_name}: {e}")
        return None
```

**Verification:**
```bash
# Check error handling is robust
grep -n "except" lisp/core/plugins_manager.py
# Should have multiple exception types handled
```

---

### 4️⃣ lisp/backend/backend.py (MERGE CAREFULLY)

**Conflict Pattern:** Audio pipeline code improved in both versions

**Decision:** Test both approaches, keep the better one

**How to Resolve:**

```bash
# View the diff
git diff lisp/backend/backend.py

# Try your version first
git checkout --ours lisp/backend/backend.py
git add lisp/backend/backend.py

# After merge, test audio playback
python -m lisp.main
# Try playing an audio file

# If upstream's version is better:
git reset HEAD lisp/backend/backend.py
git checkout --theirs lisp/backend/backend.py
git add lisp/backend/backend.py
# Test again
```

**Verification:**
```bash
# After deciding, check the file compiles
python -m py_compile lisp/backend/backend.py

# No output = success (would error if syntax problem)
```

---

### 5️⃣ lisp/plugins/timecode/ (MERGE BOTH / YOUR CUSTOM FEATURE)

**Conflict Pattern:** This is YOUR custom timecode sender

**Decision:** Keep ALL your timecode code + merge any upstream improvements

**How to Resolve:**

```bash
# Check what's in timecode directory
ls -la lisp/plugins/timecode/

# If you created this directory and it's not in upstream:
# No conflict should occur - your files are already there

# If upstream added similar files:
git diff lisp/plugins/timecode/
# Review if upstream's version would improve yours

# Option 1: Keep yours (safest)
git checkout --ours lisp/plugins/timecode/
git add lisp/plugins/timecode/

# Option 2: Merge carefully (if upstream has improvements)
# Manually edit files to combine features
git add lisp/plugins/timecode/
```

**Verification:**
```bash
# Timecode should work
python -c "from lisp.plugins.timecode import *; print('OK')"
# Should print: OK (no import errors)
```

---

### 6️⃣ lisp/i18n/**/*.ts (MERGE BOTH / ADD ALL TRANSLATIONS)

**Conflict Pattern:** Both you and upstream added new translations

**Decision:** Keep BOTH sets of translations (combine them)

**How to Resolve:**

```bash
# Option A: Keep both by default
git checkout --theirs lisp/i18n/
git add lisp/i18n/

# Then manually check if you need to add your translations back
grep -r "YOUR_CUSTOM_STRING" lisp/i18n/
# If your translations disappeared, add them back manually

# Option B: Manual merge (more work, complete control)
# For each .ts file with conflicts:
code lisp/i18n/ts/en/action_cues.ts
# Manually combine both sets of translations
# Keep all strings, avoid duplicates
git add lisp/i18n/ts/en/action_cues.ts
```

**Example of Combined Translations:**
```xml
<!-- UPSTREAM -->
<translation>Play Sound</translation>

<!-- YOUR CUSTOM -->
<translation>Play Sound (with timecode)</translation>

<!-- MERGE RESULT: Both versions -->
<location filename="..." line="123"/>
<translation>Play Sound</translation>

<location filename="..." line="456"/>
<translation>Play Sound (with timecode)</translation>
```

**Verification:**
```bash
# Check translations loaded
grep -c "translation" lisp/i18n/ts/en/lisp.ts
# Should show a large number (>100)
```

---

### 7️⃣ poetry.lock (USE UPSTREAM VERSION)

**Conflict Pattern:** Different dependency versions

**Decision:** Use upstream's versions (they're more recent)

**How to Resolve:**

```bash
# Always use upstream's
git checkout --theirs poetry.lock
git add poetry.lock

# Optional: Update your environment
poetry install --no-root

# If errors:
poetry lock --no-update
poetry install --no-root
```

**Why:**
- Upstream fixes dependency vulnerabilities
- Their pinned versions are more tested
- Your custom code doesn't depend on specific versions

**Verification:**
```bash
# Check lock file is valid
poetry check
# Should show: "All checks passed"
```

---

### 8️⃣ pyproject.toml (MERGE CAREFULLY)

**Conflict Pattern:** Different dependency requirements

**Decision:** Merge to keep BOTH your and upstream's requirements

**How to Resolve:**

```bash
# View the conflict
git diff pyproject.toml

# Manual merge approach:
code pyproject.toml

# Keep both versions of dependencies:
[tool.poetry.dependencies]
python = "^3.9"
PyQt5 = "^5.15"          # YOUR requirement (if present)
GStreamer = "^1.20"      # UPSTREAM requirement
# ... combine all

git add pyproject.toml

# Then update lock file:
poetry lock
git add poetry.lock
```

**Verification:**
```bash
# Check it's valid
poetry check
# Should show: "All checks passed"
```

---

### 9️⃣ docs/**/*.md (MERGE BOTH / COMBINE DOCUMENTATION)

**Conflict Pattern:** Different documentation improvements

**Decision:** Combine all documentation (more complete guide)

**How to Resolve:**

```bash
# Option A: Keep both by default
git checkout --theirs docs/
git add docs/

# Then manually check if you lost anything:
git diff HEAD~1 HEAD -- docs/ | grep "^-" | head -20
# Shows what was removed

# Option B: Manual merge for key files
code docs/user/installation.md
# Combine both installation guides
# Keep best of both approaches

git add docs/user/installation.md
```

**Example:**
```markdown
# Installation (Merged Documentation)

## Original Upstream Method
...original upstream instructions...

## Custom Setup for Jack Audio (Your Addition)
...your jack-specific installation...

## Troubleshooting (Combined)
- Issue from upstream guide
- Issue from your customizations
...
```

**Verification:**
```bash
# Check markdown is valid
find docs -name "*.md" -exec python -m markdown {} \;
# Should parse without errors
```

---

### 🔟 .vscode/launch.json (MERGE BOTH / KEEP DEBUG CONFIGS)

**Conflict Pattern:** Different debug configurations

**Decision:** Merge to include BOTH your and upstream's debug setups

**How to Resolve:**

```bash
# Manual merge
code .vscode/launch.json

# Combine configurations:
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Python (Upstream)",
      "type": "python",
      "request": "launch",
      "program": "${workspaceFolder}/lisp/main.py"
    },
    {
      "name": "Python with Debug (Your Addition)",
      "type": "python",
      "request": "launch",
      "program": "${workspaceFolder}/lisp/main.py",
      "args": ["-l", "debug"],
      "console": "integratedTerminal"
    }
  ]
}

git add .vscode/launch.json
```

**Verification:**
```bash
# Check it's valid JSON
python -m json.tool .vscode/launch.json > /dev/null
# No output = valid JSON
```

---

### 1️⃣1️⃣ .github/** (MERGE BOTH / KEEP ALL CI CONFIGS)

**Conflict Pattern:** Different GitHub workflows/actions

**Decision:** Merge to include BOTH workflows

**How to Resolve:**

```bash
# View what changed
git diff .github/

# Keep both versions:
git checkout --theirs .github/
# Then add back any of yours that were lost:
git checkout --ours .github/workflows/YOUR_CUSTOM_WORKFLOW.yml

git add .github/
```

**Verification:**
```bash
# Check YAML is valid
for f in .github/workflows/*.yml; do
  python -m yaml $f > /dev/null 2>&1 && echo "$f OK" || echo "$f ERROR"
done
```

---

## 🎯 Conflict Resolution Workflow

**When you encounter a conflict:**

### Step 1: Identify the File
```bash
git status
# Lists conflicted files
```

### Step 2: Check Conflict Type
```bash
git diff <filename>
# Shows <<<<<<< HEAD / ======= / >>>>>>> upstream/master sections
```

### Step 3: Use Decision Matrix Above
- Find your filename in the matrix
- Follow the STRATEGY
- Use the COMMAND

### Step 4: Resolve
```bash
# Then mark as resolved:
git add <filename>
```

### Step 5: Verify
```bash
# After ALL conflicts resolved:
git status
# Should show no "conflicted" files
# Should show "Merging" at top
```

---

## 🆘 If You're Not Sure

**Safe Default Approach:**

```bash
# When in doubt, ask git for help:
git diff --name-only --diff-filter=U
# Lists all files with unmerged changes

# For each file:
git diff <filename> | head -50
# Shows the conflict markers

# When still unsure:
# 1. Keep your version first
git checkout --ours <filename>
git add <filename>

# 2. Test thoroughly
python -m lisp.main -l debug

# 3. If works, great! If not:
git reset HEAD <filename>
git checkout --theirs <filename>
git add <filename>

# 4. Test again with upstream version
```

---

## 📋 Conflict Resolution Checklist

```
For EACH conflicted file:

[ ] Identify file type from matrix
[ ] Read decision matrix
[ ] Execute resolution command
[ ] Review result with git diff
[ ] Run git add <filename>
[ ] Check git status (no "conflicted" marker for this file)

AFTER all files resolved:

[ ] git status shows "Merging" with no conflicted files
[ ] git status shows all changes ready to commit
[ ] Ready to: git commit -m "Merge..."
```

---

## 🚨 Emergency Reset

If conflict resolution gets too complex:

```bash
# Abort everything and start over
git merge --abort

# Your working directory goes back to before merge started
# No damage - completely safe
# Then: git merge upstream/master --no-commit --no-ff
# And try again with this guide
```

---

## ✅ You're Done When

✅ `git status` shows "Merging"
✅ No files marked as "conflicted"
✅ All files in "Changes to be committed"
✅ You've reviewed git diff for major changes
✅ You understand what you're committing

**Then run:**
```bash
git commit -m "Merge upstream/master: ..."
```

Good luck! 🚀
