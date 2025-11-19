# Video Documentation

**Ethics-first video creation, hosting, and usage guidelines for CN-003.2a.1.**

---

## 📹 Video Library

### Available Videos

| Video | Duration | Topic | Accessibility | Download |
|-------|----------|-------|---------------|----------|
| `01_quick_start.mp4` | 5 min | Installation & first run | Captions, transcript, audio description | [Link TBD] |
| `02_double_slit_demo.mp4` | 10 min | Double-slit simulation walkthrough | Captions, transcript, audio description | [Link TBD] |
| `03_facilitator_guide.mp4` | 15 min | Workshop facilitation overview | Captions, transcript | [Link TBD] |
| `04_accessibility_features.mp4` | 8 min | Using nonvisual descriptions | Captions, transcript, audio description | [Link TBD] |

**Status:** Videos to be recorded following the guidelines below.

---

## 🎬 Video Creation Guidelines

### Before Recording

#### 1. Consent & Privacy Checklist

- [ ] All participants have signed consent forms (see `consent_template.md`)
- [ ] No PII visible on screen (names, emails, IP addresses)
- [ ] Synthetic data only (no real participant information)
- [ ] Recording location has neutral background (no personal items)
- [ ] Participants informed of distribution plan (public/private/org-only)

#### 2. Script Preparation

- [ ] Script written and reviewed (see `scripts/` directory)
- [ ] Ethical risk note included in script
- [ ] Accessibility notes prepared (audio descriptions, visual cues)
- [ ] Timing marked for caption sync points
- [ ] Opt-out language included in introduction

#### 3. Technical Setup

- [ ] Screen resolution: 1920x1080 (16:9 aspect ratio)
- [ ] Audio: Clear, no background noise, normalized levels
- [ ] Video: 30 fps minimum, H.264 codec
- [ ] Lighting: Even, no glare on screen
- [ ] Font size: Large enough for readability (14pt+ terminal, 18pt+ code)

### Recording Best Practices

#### Screen Recording

**Tools:**
- OBS Studio (free, open-source)
- Camtasia (paid, easier editing)
- PowerPoint (built-in screen recording)

**Settings:**
```
Resolution: 1920x1080
Frame rate: 30 fps
Bitrate: 5000 kbps (video), 192 kbps (audio)
Format: MP4 (H.264 + AAC)
```

#### Audio Narration

**Script reading tips:**
- Speak slowly and clearly (conversational pace)
- Pause between sections (easier editing and comprehension)
- Describe visual elements explicitly ("On the left side of the screen...")
- Avoid "here" or "this" without context
- State keyboard shortcuts verbally ("Press Control plus C to copy")

**Example narration:**

> "Now we'll run the simulation in dry-run mode. In the terminal, type: python double underscore slit underscore safe dot py space dash dash dry dash run. Press Enter. You'll see the output text 'DRY-RUN MODE' with a green checkmark emoji, followed by the grid parameters."

#### Visual Clarity

- **Zoom in** on terminal output (use OBS zoom filter or record at lower resolution)
- **Highlight cursor** (Windows: Settings > Ease of Access > Mouse pointer)
- **Use annotations** (arrows, circles) sparingly and remove after 2-3 seconds
- **Pause on important output** (give viewers time to read)
- **Show full commands** before pressing Enter (don't type too fast)

### After Recording

#### 4. Post-Production Checklist

- [ ] Trim dead air and mistakes
- [ ] Add chapter markers (every 1-2 minutes)
- [ ] Normalize audio levels (-3 dB peak)
- [ ] Add intro slate (title, license, consent statement)
- [ ] Add outro slate (resources, contact, license)
- [ ] Export with high quality settings

#### 5. Accessibility Processing

- [ ] Generate auto-captions (YouTube, Amara, or Whisper AI)
- [ ] Manually correct captions (100% accuracy required)
- [ ] Add audio description track (if visual-heavy)
- [ ] Create full transcript (see `transcripts/` directory)
- [ ] Test with screen reader (NVDA, JAWS, VoiceOver)

#### 6. Metadata & Distribution

- [ ] Add descriptive title (include module code: "CN-003.2a.1 — Quick Start")
- [ ] Write clear description (include ethical risk note)
- [ ] Tag appropriately (quantum, education, accessibility)
- [ ] Set license (CC BY-SA 4.0 for videos)
- [ ] Enable downloads (org-managed hosting)
- [ ] Provide multiple formats (MP4, WebM)

---

## 📝 Video Scripts

### Script Template

See `scripts/video_script_template.md` for the standard format.

**Required sections:**
1. **Introduction** — Title, consent statement, opt-out reminder
2. **Overview** — What this video covers, prerequisites
3. **Main Content** — Step-by-step with visual descriptions
4. **Conclusion** — Recap, resources, contact
5. **Ethical Risk Note** — Brief statement of any risks
6. **Accessibility Notes** — Audio description cues

### Example Script Excerpt

```markdown
## Introduction (0:00 - 0:30)

**Narrator:**
"Welcome to CN-003.2a.1, the Quantum Interference Educational Module. 
This video shows how to install and run your first simulation. 
If you prefer text instructions, see the README file linked in the description. 
You can pause or skip ahead at any time."

**Visual:** Title card with module code and video title

**Accessibility note:** Audio description matches on-screen text
```

---

## 📄 Transcripts

All videos MUST have full transcripts in `transcripts/` directory.

### Transcript Format

```markdown
# Video Title — Transcript

**Module:** CN-003.2a.1  
**Duration:** 10:23  
**Speaker:** [Name or "Narrator"]  
**Date:** 2025-11-19

---

## [0:00] Introduction

Narrator: "Welcome to CN-003.2a.1..."

[Visual: Title card showing "Quick Start Guide"]

## [0:30] Installation

Narrator: "First, open PowerShell or your terminal..."

[Visual: Windows Start menu, search for PowerShell]

...
```

### Accessibility Requirements

- **Timestamps** every 30 seconds or at scene changes
- **Visual descriptions** in brackets for non-audio content
- **Speaker labels** for multi-person videos
- **Sound effects** noted in brackets [keyboard typing], [application opens]

---

## 🎤 Captions & Subtitles

### Caption Standards

- **Format:** SRT or WebVTT
- **Accuracy:** 100% (manually corrected after auto-generation)
- **Sync:** Within 100ms of audio
- **Reading speed:** Max 160 words per minute
- **Line length:** Max 42 characters per line, 2 lines max
- **Duration:** Min 1 second, max 7 seconds per caption

### Generating Captions

**Option 1: YouTube Auto-Captions (then manually correct)**
1. Upload private video to YouTube
2. Generate auto-captions
3. Download and manually correct
4. Export as SRT

**Option 2: Whisper AI (local, private)**
```bash
pip install openai-whisper
whisper video.mp4 --model medium --output_format srt
# Then manually correct output
```

**Option 3: Amara (community captioning)**
- Upload to amara.org
- Request community captions
- Review and approve

### Caption File Example

```srt
1
00:00:00,000 --> 00:00:03,500
Welcome to CN-003.2a.1,
the Quantum Interference Module.

2
00:00:03,500 --> 00:00:07,000
This video shows how to install
and run your first simulation.
```

---

## 🔊 Audio Descriptions

For visual-heavy content, provide an **audio description track** (separate audio file with extended descriptions during pauses).

### When to Add Audio Descriptions

- Graphs and plots (describe axes, trends, colors)
- Terminal output (read key values aloud)
- UI interactions (describe what's being clicked)
- Animations (describe motion and changes)

### Audio Description Example

**Original narration:** "Now we'll run the simulation."

**Audio description track:** "Now we'll run the simulation. The cursor moves to the terminal window. The user types 'python double_slit_safe.py --dry-run' and presses Enter. The terminal displays several lines of green text showing initial parameters. The first line reads 'DRY-RUN MODE' with a checkmark. Below that, grid parameters show N equals 512, dt equals 0.001, and steps equals 100."

---

## 🌐 Hosting & Distribution

### Ethical Hosting Requirements

- **Org-managed platform** (Vimeo, YouTube channel, self-hosted)
- **No tracking without consent** (disable analytics or anonymize)
- **Download option** (for offline viewing and archiving)
- **Privacy-respecting** (no ads, no data harvesting)
- **Accessible player** (keyboard navigation, screen reader compatible)

### Recommended Platforms

1. **Vimeo Pro** ($20/mo)
   - Privacy controls
   - Download enabled
   - No ads
   - Good accessibility

2. **YouTube (unlisted/public)**
   - Free
   - Good auto-captions
   - Widely accessible
   - Analytics (can be disabled)

3. **Self-Hosted (Peertube)**
   - Full control
   - Open source
   - Requires server
   - Federated (optional)

### Distribution Checklist

- [ ] Upload to org-managed account (not personal)
- [ ] Enable downloads
- [ ] Add captions (SRT/VTT)
- [ ] Add transcript link in description
- [ ] Set license (CC BY-SA 4.0)
- [ ] Include ethical risk note in description
- [ ] Link to support resources
- [ ] Provide alternative formats (low-bandwidth option)

---

## 🛡️ Privacy & Consent

### Consent Template

See `consent_template.md` for the full form.

**Required consent elements:**
- Participant name and signature
- Recording date and context
- Distribution scope (public/private/org-only)
- Retention period
- Opt-out clause (can request removal)
- Contact for concerns (org inbox)

### Privacy Safeguards

- **No PII on screen** (blur names, emails, IP addresses)
- **Synthetic data only** (no real participant information)
- **Neutral environment** (no personal items, locations)
- **Secure storage** (encrypted, org-managed)
- **Limited retention** (delete source files after 2 years unless archival value)

### Participant Rights

- **Review before publication** (share draft video)
- **Request edits** (blur face, remove sections)
- **Withdraw consent** (remove video within 30 days)
- **Anonymity** (option to not be credited)

---

## 📊 Video Metadata Template

For each video, create a metadata file: `videos/metadata/video_name.yml`

```yaml
title: "CN-003.2a.1 — Quick Start Guide"
duration: "05:23"
date: "2025-11-19"
speakers:
  - "Narrator (anonymous)"
topics:
  - "Installation"
  - "First run"
  - "Dry-run mode"
accessibility:
  - "Captions (English)"
  - "Transcript"
  - "Audio description"
ethical_risk_note: |
  This video includes terminal commands and screen recordings.
  No personal data is shown. All examples use synthetic data.
  Viewers may experience anxiety around technical content.
consent:
  - all_participants_signed: true
  - consent_forms_archived: true
  - distribution_scope: "public"
license: "CC BY-SA 4.0"
download_url: "https://example.org/videos/01_quick_start.mp4"
transcript_url: "transcripts/01_quick_start.md"
captions_url: "captions/01_quick_start.srt"
```

---

## 🎓 Video Series Plan

### Beginner Series (5 videos, ~30 min total)

1. **Quick Start** (5 min) — Installation, first run
2. **Understanding the Output** (6 min) — Norm checks, grid parameters
3. **Safe vs Production Mode** (4 min) — Dry-run and --allow-production
4. **Reading the Placard** (5 min) — Understanding assumptions and limitations
5. **Getting Help** (3 min) — Resources, support contacts

### Intermediate Series (4 videos, ~40 min total)

1. **Double-Slit Physics** (10 min) — Wave-particle duality, interference
2. **Simulation Details** (12 min) — Split-step method, CAP boundaries
3. **Parameter Tuning** (8 min) — Grid size, timestep, convergence
4. **Troubleshooting** (6 min) — Common errors, norm drift

### Facilitator Series (3 videos, ~35 min total)

1. **Facilitator Overview** (15 min) — Workshop structure, opt-outs
2. **Accessibility in Practice** (12 min) — Nonvisual descriptions, plain language
3. **Handling Distress** (8 min) — Trauma-informed responses, support resources

### Advanced Series (3 videos, ~45 min total)

1. **Contributing Code** (15 min) — PR workflow, ethics review
2. **Numerical Stability** (12 min) — Norm conservation, CAP tuning
3. **Adding New Simulations** (18 min) — Safe defaults, runtime guards

---

## 🔧 Tools & Software

### Recording

- **OBS Studio** (free) — [obsproject.com](https://obsproject.com/)
- **Camtasia** (paid) — [techsmith.com/video-editor.html](https://www.techsmith.com/video-editor.html)
- **PowerPoint** — Built-in screen recording

### Editing

- **DaVinci Resolve** (free) — Professional editing
- **Shotcut** (free) — Simple cuts and captions
- **Adobe Premiere** (paid) — Industry standard

### Captions

- **Whisper AI** (free, local) — [github.com/openai/whisper](https://github.com/openai/whisper)
- **YouTube Auto-Captions** (free) — Then manually correct
- **Amara** (free, community) — [amara.org](https://amara.org/)

### Accessibility Testing

- **NVDA** (free, Windows) — [nvaccess.org](https://www.nvaccess.org/)
- **JAWS** (paid, Windows) — [freedomscientific.com/products/software/jaws/](https://www.freedomscientific.com/products/software/jaws/)
- **VoiceOver** (free, macOS) — Built-in

---

## 📋 Pre-Publication Checklist

Before publishing any video:

- [ ] **Consent obtained** from all participants
- [ ] **PII removed** (blur, redact, or use synthetic data)
- [ ] **Captions accurate** (manually corrected, 100% accurate)
- [ ] **Transcript complete** (timestamps, visual descriptions)
- [ ] **Audio description** added (if visual-heavy)
- [ ] **Ethical risk note** in description
- [ ] **License stated** (CC BY-SA 4.0)
- [ ] **Download enabled**
- [ ] **Support resources linked**
- [ ] **Tested with screen reader**
- [ ] **Metadata file created**
- [ ] **Two approvals obtained** (technical + ethics)

---

## 🆘 Support Resources

Include in every video description:

```
Support Resources:
- Crisis Text Line: Text HOME to 741741
- 988 Suicide & Crisis Lifeline: 988 or chat at 988lifeline.org
- Project Contact: [Org inbox from README.md]

If this video raises concerns or distress, please reach out.
```

---

## 📞 Contact

**Questions about video creation?** Use the org inbox (see README.md).  
**Request video removal?** Contact within 30 days of publication.

---

## 📜 License

**Video content:** CC BY-SA 4.0  
**Video scripts:** CC BY-SA 4.0  
**Code shown in videos:** MIT (see LICENSE)

You may remix and share videos with attribution and same license.
