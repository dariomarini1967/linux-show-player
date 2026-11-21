# Your Custom Linux Show Player Features

## Overview

Your fork (dariomarini1967/linux-show-player) has been enhanced with several key features while maintaining compatibility with upstream. This document serves as a reference for your customizations.

---

## 🎯 Key Custom Features

### 1. Version Identification (10.x.x)

**Location:** `lisp/__init__.py`

Your custom builds are versioned as **10.6.5** (instead of upstream's 0.6.5) to clearly distinguish your release.

```python
__version_info__ = (10, 6, 5)
```

**Purpose:** Easily identify which version users are running when they report bugs.

**Migration Notes:** Keep this convention going forward (10.6.6, 10.6.7, etc.)

---

### 2. Jack Audio as Default Output

**Location:** `lisp/default.json`

Jack is configured as the preferred audio output system, providing:
- Better latency for live performance
- Professional-grade audio routing
- Integration with other professional audio tools

**Current Setting:**
```json
{
  "audio_backend": "jack"  // or similar configuration
}
```

**Why:** Jack provides superior timing control for stage productions compared to PulseAudio.

**Keep in Merge:** YES - This is a user-facing improvement

---

### 3. Enhanced Pipeline Editor

**Location:** `lisp/backend/` and related UI files

Improvements include:
- Better visual representation of audio effects chains
- Improved drag-and-drop functionality
- Enhanced UI for adding/removing effects
- Better error handling for invalid pipelines

**Files Modified:**
- `lisp/backend/backend.py`
- `lisp/backend/media.py`
- UI-related files in `lisp/plugins/`

**Why:** Makes complex audio routing more intuitive for users

**Keep in Merge:** YES - Important UX improvement

---

### 4. Custom ArtTimeCode Sender

**Location:** `lisp/plugins/timecode/` and `lisp/core/`

Replaced the OLA (Open Lighting Architecture) plugin with a custom ArtTimeCode implementation:

**Benefits:**
- Direct DMX/MIDI timecode support
- No external OLA dependency
- Smaller footprint
- Faster timecode transmission

**Key Files:**
- `lisp/plugins/timecode/` - Core timecode implementation
- `lisp/i18n/ts/en/timecode.ts` - UI strings
- `docs/user/plugins/timecode.md` - User documentation

**Usage:** Automatically sends Art-Net timecode to compatible lighting consoles

**Keep in Merge:** YES - Important feature for theatrical productions

---

### 5. Defensive Plugin Loader Improvements

**Location:** `lisp/core/plugin_loader.py` and `lisp/core/plugins_manager.py`

Enhancements:
- Better error handling for missing plugins
- Graceful degradation when plugins fail to load
- Improved logging for plugin issues
- Network plugin optionally disabled in default config

**Changes Include:**
- Try/except blocks for plugin loading
- Fallback mechanisms for critical plugins
- Better error messages for users

**Why:** Prevents the entire application from crashing if one plugin has issues

**Keep in Merge:** YES - Important stability feature

---

### 6. Network Plugin Control

**Location:** `lisp/default.json`

The network plugin can be disabled via configuration:

```json
{
  "plugins": {
    "network": {
      "enabled": false
    }
  }
}
```

**Why:** Some users don't need network control and prefer minimal dependencies

**Keep in Merge:** YES - User choice/flexibility

---

### 7. Translation Improvements

**Location:** `lisp/i18n/ts/en/`

Enhanced translations and new strings for:
- Action cues (`action_cues.ts`) - 72+ line changes
- Controller settings (`controller.ts`)
- Core messages (`lisp.ts`)
- OSC control (`osc.ts`)
- Timecode features (`timecode.ts`)

**Purpose:** Better UI clarity and user guidance

**Keep in Merge:** YES - User-facing improvements

---

### 8. UI/UX Enhancements

**Key Improvements:**

#### Cue Improvements
- Better visual feedback for cue properties
- Clearer separation of cue controls
- Updated naming conventions

**Files Modified:**
- `lisp/cues/cue.py`
- `lisp/plugins/action_cues/` - Multiple files
- `lisp/plugins/cart_layout/cue_widget.py`

#### Controller Improvements
- Enhanced MIDI control handling
- Better OSC support
- Improved keyboard shortcut handling

**Files Modified:**
- `lisp/plugins/controller/controller.py`
- `lisp/plugins/controller/protocols/keyboard.py`

**Keep in Merge:** YES - UX improvements benefit all users

---

### 9. Documentation Updates

**Location:** `docs/user/`

**Enhanced Topics:**
- Installation process (`installation.md`)
- Cue usage guide (`cues/index.md`)
- Timecode setup (`plugins/timecode.md`)

**Why:** Better user onboarding and feature discovery

**Keep in Merge:** YES - Helps users understand features

---

### 10. Development Environment Setup

**Location:** `.github/` and `.vscode/`

**Files Added:**
- `.github/copilot-instructions.md` - AI assistant instructions
- `.vscode/launch.json` - Debug configuration

**Purpose:** 
- Help contributors understand project structure
- Enable easier debugging in VS Code
- Consistency for development workflow

**Keep in Merge:** YES - Helps future contributors

---

## 📊 Summary Table

| Feature | Location | Priority | Keep in Merge | Notes |
|---------|----------|----------|---------------|-------|
| Version 10.x.x | `lisp/__init__.py` | HIGH | YES | Identifies custom builds |
| Jack Default | `default.json` | HIGH | YES | Better audio performance |
| Pipeline Editor | `lisp/backend/` | MEDIUM | YES | UX improvement |
| ArtTimeCode | `lisp/plugins/timecode/` | MEDIUM | YES | Key feature |
| Plugin Loader | `lisp/core/` | MEDIUM | YES | Stability |
| Translations | `lisp/i18n/` | MEDIUM | YES | UX improvement |
| Documentation | `docs/user/` | MEDIUM | YES | User help |
| Dev Tools | `.vscode/`, `.github/` | LOW | YES | Developer experience |

---

## 🔄 Merge Strategy for Each Feature

### Version File - Special Handling Required ⚠️
```bash
# Keep YOUR version, not upstream's
# In merge conflicts, choose: (10, 6, 5)
```

### Configuration Files - Review Carefully
```bash
# Keep your Jack default setting
# Review any upstream defaults
# Merge carefully, keeping both improvements
```

### Core Code Changes - Test Thoroughly
```bash
# Verify plugin loader still works
# Test ArtTimeCode functionality
# Check error handling
```

### Documentation - Merge Both
```bash
# Your documentation + upstream's
# Combine for more complete docs
```

---

## 🧪 Testing After Merge

### Essential Tests

1. **Application Startup**
   ```bash
   python -m lisp.main -l debug
   # Check for errors in console
   ```

2. **Audio System**
   ```bash
   # Verify Jack is available and selected
   # Test audio playback
   # Check plugin chain displays correctly
   ```

3. **Timecode**
   ```bash
   # Verify ArtTimeCode sender works
   # Test with compatible lighting console
   # Check timecode output
   ```

4. **Plugin Loading**
   ```bash
   # Open preferences
   # Check all plugins load without errors
   # Verify network plugin (enabled/disabled) state
   ```

5. **Controller Features**
   ```bash
   # Test MIDI control
   # Test OSC control
   # Test keyboard shortcuts
   ```

---

## 🚀 Going Forward

### Version Numbering Strategy

After merging, continue with:
- **10.6.5** (current)
- **10.6.6** (next patch)
- **10.7.0** (next minor with features)
- **11.0.0** (major release with breaking changes)

This keeps your fork clearly distinct from upstream (which uses 0.x.x versioning).

### Maintenance Schedule

Suggested schedule for upstream integration:

```
Every 2 weeks: git fetch upstream master (check for critical fixes)
Every month: git merge upstream master (integrate improvements)
Quarterly: Review all recent upstream changes (plan compatibility)
```

### Contributing Back

Consider contributing these features to upstream if they align with Francesco's vision:

- **Likely to merge upstream:** Timecode improvements, documentation
- **Probably specific to you:** Jack default (may be user preference)
- **Too specialized:** Some UI customizations may be specific to your use case

---

## 📝 Notes for Contributors

If other developers work on your fork:

1. **Document version:** Always explain why version is 10.x.x
2. **Audio default:** Explain Jack choice and how to change it
3. **Features:** Link to this document for feature overview
4. **Merge conflicts:** Refer to MERGE_STRATEGY.md for guidance

---

## 🔐 Preserving Your Features After Merge

### During Merge Conflict

For each file type:

| File Type | Action | Rationale |
|-----------|--------|-----------|
| `lisp/__init__.py` | KEEP YOURS (10.6.5) | Version identification |
| `default.json` | MERGE CAREFULLY | Keep Jack, add upstream defaults |
| `poetry.lock` | USE UPSTREAM | Latest dependencies |
| `lisp/core/plugin_*.py` | MERGE CAREFULLY | Combine improvements |
| `lisp/i18n/**/*.ts` | MERGE CAREFULLY | Add all translations |
| `docs/**` | MERGE BOTH | Combine documentation |
| `.github/*` | MERGE BOTH | Combine configs |

### After Merge

```bash
# Verify all your features still work
grep -n "jack" lisp/default.json         # Jack default
grep -n "10, 6" lisp/__init__.py         # Version
python -m lisp.plugins timecode          # Timecode loads
```

---

## 🎯 Recommended Actions

1. **Before merge:** Read MERGE_STRATEGY.md completely
2. **During merge:** Test after resolving each major conflict section
3. **After merge:** Run full test suite (if any exists)
4. **Before push:** Verify all custom features still work

---

## 📞 Quick Reference

**To preserve a custom feature during merge:**
1. Identify which file(s) contain it
2. During conflicts, choose your version
3. Test that feature after merge
4. Push to your fork

**If a custom feature breaks after merge:**
1. Check merge conflicts in that file
2. Manually review upstream changes
3. Reapply your customization
4. Test thoroughly
5. Commit fix
