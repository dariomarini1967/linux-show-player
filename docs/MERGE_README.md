# Linux Show Player - Git Upstream Merge Documentation

## 📚 Documentation Overview

This folder contains comprehensive guides for merging your Linux Show Player fork with Francesco Ceruti's upstream repository while preserving all your customizations.

### Documents in This Folder

| Document | Purpose | Read Time |
|----------|---------|-----------|
| **CUSTOM_FEATURES.md** | 📋 Inventory of all your custom features and improvements | 10 min |
| **MERGE_STRATEGY.md** | 🗺️ Complete step-by-step merge strategy with examples | 20 min |
| **CONFLICT_RESOLUTION_REFERENCE.md** | 🎯 Detailed guide for each type of merge conflict | 15 min |
| **EXECUTION_CHECKLIST.md** | ✅ Interactive checklist to follow during merge | 5 min (reference) |
| **README.md** | 📖 This file - overview and quick start | 5 min |

---

## 🎯 Quick Start (3 Steps)

### For Experienced Git Users
```bash
cd /home/marini/linux-show-player_CUSTOM

# 1. Backup
git branch backup-before-upstream-merge
git push origin backup-before-upstream-merge

# 2. Merge
git remote add upstream git@github.com:FrancescoCeruti/linux-show-player.git
git fetch upstream master
git merge upstream/master --no-commit --no-ff

# 3. Resolve conflicts using CONFLICT_RESOLUTION_REFERENCE.md, then:
git status  # Verify all resolved
git commit -m "Merge upstream/master: integrate latest improvements"
git push origin master
```

### For Everyone Else
1. **Read MERGE_STRATEGY.md** (20 minutes) - Understand the process
2. **Follow EXECUTION_CHECKLIST.md** - Execute step by step
3. **Use CONFLICT_RESOLUTION_REFERENCE.md** - When conflicts occur

---

## 📋 What You're Preserving

Your fork has 10 key custom features:

1. **Custom Version 10.6.5** - Identifies your releases
2. **Jack Audio Default** - Better audio performance for live shows
3. **Enhanced Pipeline Editor** - Improved audio effects UI
4. **Custom ArtTimeCode Sender** - Direct DMX/MIDI timecode without OLA
5. **Defensive Plugin Loader** - Graceful error handling
6. **Network Plugin Control** - Optional disable via config
7. **Translation Improvements** - Better UI messages
8. **UI/UX Enhancements** - Better cue and controller handling
9. **Documentation Updates** - More complete user guides
10. **Development Environment** - VS Code and GitHub configs

**→ See CUSTOM_FEATURES.md for detailed descriptions**

---

## 🔄 Merge Process Overview

```
┌─────────────────────────────────────────────────────────┐
│ PHASE 1: Setup                                          │
│ - Create backup branch                                  │
│ - Add upstream remote                                   │
│ - Fetch latest upstream code                            │
└─────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────┐
│ PHASE 2: Merge                                          │
│ - Start merge (non-destructive)                         │
│ - Resolve conflicts one by one                          │
│ - Verify all conflicts resolved                         │
└─────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────┐
│ PHASE 3: Testing                                        │
│ - Test application startup                             │
│ - Verify custom features work                          │
│ - Test audio, timecode, plugins                        │
└─────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────┐
│ PHASE 4: Push                                           │
│ - Push merge commit to your fork                        │
│ - Verify on GitHub                                      │
└─────────────────────────────────────────────────────────┘
                            ↓
                    ✅ SUCCESS
```

---

## 🚨 Key Decision Points

### File: lisp/__init__.py (Version)
```
⚠️ ALWAYS KEEP YOUR VERSION (10.6.5)
✅ Command: git checkout --ours lisp/__init__.py
```

### File: lisp/default.json (Config)
```
✅ MERGE CAREFULLY - keep Jack default + add upstream's new settings
📝 Manual edit required
```

### File: lisp/plugins/timecode/ (Custom Feature)
```
✅ KEEP ALL YOUR CODE - this is your custom addition
✅ Command: git checkout --ours lisp/plugins/timecode/
```

### File: poetry.lock (Dependencies)
```
✅ USE UPSTREAM'S VERSION - more recent and tested
✅ Command: git checkout --theirs poetry.lock
```

**→ See CONFLICT_RESOLUTION_REFERENCE.md for all 11 file types**

---

## ⚠️ Safety Measures

### Before Starting
```bash
# Create a backup branch you can always return to
git branch backup-before-upstream-merge
git push origin backup-before-upstream-merge
```

### During Merge (Before Committing)
```bash
# If anything goes wrong, completely safe to abort:
git merge --abort
# Returns to state before merge started
# No data lost, nothing committed
```

### After Pushing (If Needed to Undo)
```bash
# Reset to your backup
git reset --hard backup-before-upstream-merge
git push origin master --force
```

---

## 🧪 Testing After Merge

After resolving conflicts and completing the merge, verify:

```bash
# 1. Application starts
python -m lisp.main -l debug
# Press Ctrl+C after checking no errors

# 2. Custom version is preserved
grep __version_info__ lisp/__init__.py
# Should show: (10, 6, 5)

# 3. Jack is default
grep audio_backend lisp/default.json
# Should show: "jack"

# 4. Timecode loads
ls lisp/plugins/timecode/
# Should list timecode files

# 5. No critical errors
python -m lisp.main -l error 2>&1 | grep -i "error"
# Should be empty or only warnings
```

---

## 📅 Recommended Merge Schedule

| Timing | Action |
|--------|--------|
| **Weekly** | `git fetch upstream master` - check what's new |
| **Monthly** | `git merge upstream/master` - integrate improvements |
| **After Merge** | Test thoroughly before pushing to production |
| **After 1-2 Weeks** | Delete backup branch if all working |

---

## 🗂️ Your Repository Structure

```
/home/marini/linux-show-player_CUSTOM/
├── lisp/
│   ├── __init__.py                    ← Version (10.6.5) - KEEP YOURS
│   ├── default.json                   ← Config - MERGE CAREFULLY
│   ├── backend/                       ← Audio code - MERGE CAREFULLY
│   ├── core/
│   │   ├── plugins_manager.py         ← Error handling - MERGE CAREFULLY
│   │   └── plugin_loader.py
│   ├── plugins/
│   │   ├── timecode/                  ← YOUR CUSTOM FEATURE - KEEP ALL
│   │   ├── controller/
│   │   └── action_cues/
│   ├── i18n/                          ← Translations - MERGE BOTH
│   └── ui/
├── docs/                              ← Documentation - MERGE BOTH
├── poetry.lock                        ← Dependencies - USE UPSTREAM
├── pyproject.toml                     ← Project config - MERGE CAREFULLY
├── .vscode/
│   └── launch.json                    ← Debug config - MERGE BOTH
├── .github/                           ← CI/CD - MERGE BOTH
└── README.md
```

---

## 🎓 Learning Resources

If you want to understand git merge conflicts better:

```bash
# Git documentation
man git-merge
git help merge

# Understand merge conflicts
git help merge-conflict

# 3-way merge tool (VS Code)
# Open file, Press: Cmd+K Cmd+D

# Terminal merge tool (Meld)
sudo apt install meld
git mergetool -t meld <filename>
```

---

## 📞 Getting Help

### If You Get Stuck

**Problem: "I don't know if I should keep my version or upstream's"**
→ Read the **CONFLICT_RESOLUTION_REFERENCE.md** for that specific file

**Problem: "I have merge conflicts I can't resolve"**
→ Abort with `git merge --abort` and start over

**Problem: "I already pushed, but now something is broken"**
→ See MERGE_STRATEGY.md → "If Something Goes Wrong"

**Problem: "I'm not sure what I'm looking at"**
→ Run `git diff <filename>` to see the conflict markers explained

---

## ✅ Merge Success Checklist

Your merge is successful when ALL of these are TRUE:

- ✅ `git status` shows "On branch master, nothing to commit"
- ✅ Application starts without crashes
- ✅ Your version (10.6.5) is preserved
- ✅ Jack audio backend is still default
- ✅ Timecode sender loads and works
- ✅ Plugin loader gracefully handles errors
- ✅ All translations display correctly
- ✅ GitHub shows merge commit in master history
- ✅ All features you use work correctly

---

## 🚀 Ready to Start?

**Before executing your merge:**

1. ✅ Read CUSTOM_FEATURES.md (10 minutes)
   - Understand what you're protecting

2. ✅ Read MERGE_STRATEGY.md (20 minutes)
   - Learn the step-by-step process

3. ✅ Have CONFLICT_RESOLUTION_REFERENCE.md ready
   - Use as reference during merge

4. ✅ Follow EXECUTION_CHECKLIST.md during merge
   - Tick off each step

**Then execute:**
```bash
cd /home/marini/linux-show-player_CUSTOM
git branch backup-before-upstream-merge
git push origin backup-before-upstream-merge
git remote add upstream git@github.com:FrancescoCeruti/linux-show-player.git
git fetch upstream master
git merge upstream/master --no-commit --no-ff
# ... resolve conflicts ...
# ... run tests ...
# ... push to GitHub ...
```

---

## 📝 Notes

- **This is completely reversible** - backup branch preserves your current state
- **Abort anytime** - `git merge --abort` returns you to before merge started
- **Test thoroughly** - Better to find issues before pushing to production
- **Document as you go** - Note which files had conflicts for next merge

---

## 🎯 Final Words

Your fork has valuable customizations that make LiSP better for your use case. This merge process is designed to:

1. ✅ Preserve ALL your improvements
2. ✅ Integrate Francesco's latest fixes and features  
3. ✅ Keep your release versioning intact
4. ✅ Maintain your audio/timecode pipeline choices
5. ✅ Support future merges with confidence

**You've got this! 🚀**

---

**Last Updated:** This guide assumes:
- Your fork is at: `https://github.com/dariomarini1967/linux-show-player`
- Upstream is at: `https://github.com/FrancescoCeruti/linux-show-player`
- Your custom version is: 10.6.5
- Your custom features are as listed in CUSTOM_FEATURES.md

If your situation is different, adjust the guides accordingly.
