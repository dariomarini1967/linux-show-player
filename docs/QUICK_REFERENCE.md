# Quick Reference Card

## 📍 Documentation Location
```
/home/marini/linux-show-player_CUSTOM/docs/
```

## 🚀 5-Minute Start
```bash
cd /home/marini/linux-show-player_CUSTOM

# 1. Create backup
git branch backup-before-upstream-merge
git push origin backup-before-upstream-merge

# 2. Fetch upstream
git fetch upstream master

# 3. Start merge (conflicts will appear)
git merge upstream/master --no-commit --no-ff

# 4. Follow EXECUTION_CHECKLIST.md to resolve conflicts

# 5. Complete merge
git commit -m "Merge upstream/master: integrate latest improvements"
git push origin master
```

## 📚 Documentation Guide

### By Role
- **New to merging?** → Start: `docs/MERGE_GUIDE_INDEX.md`
- **Know git?** → Start: `docs/MERGE_STRATEGY.md`
- **Git expert?** → Start: `docs/MERGE_QUICK_START.md`

### By Phase
- **Before merge:** `docs/MERGE_GUIDE_INDEX.md` → `docs/CUSTOM_FEATURES.md`
- **During merge:** `docs/EXECUTION_CHECKLIST.md` + `docs/CONFLICT_RESOLUTION_REFERENCE.md`
- **After merge:** `docs/EXECUTION_CHECKLIST.md` (testing section)

### By Problem
- **What am I protecting?** → `docs/CUSTOM_FEATURES.md`
- **How do I do this?** → `docs/MERGE_STRATEGY.md`
- **What about conflicts in X file?** → `docs/CONFLICT_RESOLUTION_REFERENCE.md`
- **What's my next step?** → `docs/EXECUTION_CHECKLIST.md`
- **Show me visually** → `docs/VISUAL_GUIDE.md`
- **I'm in a hurry** → `docs/MERGE_QUICK_START.md`

## ⚠️ Key Decision Rules

| File | Decision |
|------|----------|
| `lisp/__init__.py` | ALWAYS YOURS (10.6.5) |
| `lisp/default.json` | MERGE (keep Jack + add new) |
| `lisp/core/plugins_manager.py` | MERGE (combine error handling) |
| `lisp/plugins/timecode/` | KEEP ALL (your custom feature) |
| `poetry.lock` | USE UPSTREAM |
| `docs/**/*.md` | MERGE BOTH |

For other files: See `docs/CONFLICT_RESOLUTION_REFERENCE.md`

## 🆘 Emergency Commands

### Stop the Merge (Before Commit)
```bash
git merge --abort
# Zero data loss, can retry
```

### Revert After Push
```bash
git reset --hard backup-before-upstream-merge
git push origin master --force
```

## ✅ Success Checklist

- [ ] App starts without crashes
- [ ] Version is 10.6.5 (preserved)
- [ ] Jack is default audio
- [ ] Timecode loads
- [ ] All custom features work
- [ ] GitHub shows merge in history

## 📊 Time Estimates

- **Preparation:** 15-55 min (depending on experience)
- **Actual merge:** 30 min - 2 hours
- **Testing:** 15 min
- **Total:** 1-3 hours (first time)

## 🎯 Your 10 Custom Features

**Critical (Always Keep):**
- Version 10.6.5
- Jack Audio Default  
- Custom ArtTimeCode Sender

**Important (Should Keep):**
- Enhanced Pipeline Editor
- Defensive Plugin Loader
- Improved Translations
- UI/UX Enhancements
- Documentation Updates

**Nice to Have:**
- Dev Configs
- Network Plugin Control

## 📖 All Files at a Glance

| File | Size | Purpose |
|------|------|---------|
| **MERGE_GUIDE_INDEX.md** | 5 KB | Navigation guide |
| **INDEX.md** | 12 KB | Reference by role |
| **MERGE_README.md** | 12 KB | Overview & quick start |
| **CUSTOM_FEATURES.md** | 10 KB | Your customizations |
| **MERGE_STRATEGY.md** | 7 KB | 7-phase process |
| **CONFLICT_RESOLUTION_REFERENCE.md** | 14 KB | Conflict handling |
| **EXECUTION_CHECKLIST.md** | 9 KB | Interactive checklist |
| **VISUAL_GUIDE.md** | 13 KB | Diagrams & examples |
| **MERGE_QUICK_START.md** | 7 KB | Express version |
| **QUICK_REFERENCE.md** | This file | Cheat sheet |

## 🎓 What You'll Learn

✓ How git merge works
✓ How to handle conflicts
✓ How to preserve custom features
✓ How to test after merge
✓ How to safely revert
✓ How to maintain a fork
✓ How to merge regularly

## 🚀 Ready? Start Here

```bash
cd /home/marini/linux-show-player_CUSTOM/docs/
cat MERGE_GUIDE_INDEX.md
```

Then choose your path based on experience level.

---

**Need help?** Each document has troubleshooting sections.
**Still stuck?** See "If Something Goes Wrong" in MERGE_STRATEGY.md
