# Video Production Quick Reference

**Fast reference guide for creating ethics-first educational videos.**

---

## \ud83c\udfa5 Before Recording

### 1. Complete Checklist (5 minutes)

- [ ] Script written using `scripts/video_script_template.md`
- [ ] Ethical risk note included
- [ ] Consent forms signed (if participants)
- [ ] PII removed from screen (no emails, names, IPs)
- [ ] Test recording setup (audio, video, lighting)

### 2. Required Files

- **Script:** `videos/scripts/[video_name].md`
- **Consent:** `videos/consent_template.md` (if participants)
- **Placard:** Print `assets/placard_template.md` if workshop

---

## \ud83c\udfac Recording Settings

### OBS Studio Quick Setup

```
Video:
- Resolution: 1920x1080
- FPS: 30
- Encoder: x264
- Bitrate: 5000 kbps

Audio:
- Sample rate: 48 kHz
- Bitrate: 192 kbps
- Normalize: -3 dB peak

Output:
- Format: MP4
- Codec: H.264 + AAC
```

### Screen Visibility

- Terminal font: 14pt minimum
- Code font: 18pt minimum
- Zoom: 120% for terminal output
- Cursor: Enable highlighting (Windows: Settings > Mouse pointer)

---

## \u270f\ufe0f After Recording

### 1. Post-Production (30 minutes per 10 min video)

- [ ] Trim dead air and mistakes
- [ ] Add intro slate (5 sec)
- [ ] Add outro slate (5 sec)
- [ ] Add chapter markers (every 1-2 min)
- [ ] Normalize audio (-3 dB)
- [ ] Export MP4 (H.264, 1080p, 30fps)

### 2. Accessibility (15 minutes per 10 min video)

- [ ] Generate auto-captions (Whisper AI or YouTube)
- [ ] Manually correct captions (100% accuracy)
- [ ] Create transcript in `transcripts/[video_name].md`
- [ ] Add audio description (if visual-heavy)
- [ ] Test with screen reader (NVDA/JAWS/VoiceOver)

### 3. Distribution (10 minutes)

- [ ] Upload to org-managed platform (Vimeo/YouTube)
- [ ] Enable downloads
- [ ] Add captions (SRT/VTT)
- [ ] Write description with ethical risk note
- [ ] Link to support resources (988 Lifeline, org inbox)
- [ ] Set license: CC BY-SA 4.0
- [ ] Create metadata file: `videos/metadata/[video_name].yml`

---

## \ud83d\udcdd Required Description Template

```
CN-003.2a.1 — [Video Title]

[Brief description of what's covered]

⚠️ Ethical Risk Note:
[Brief statement of potential risks for viewers]

📚 Resources:
- README: [Short URL]
- Transcripts: [URL to transcripts/]
- Support: 988 Lifeline (988lifeline.org)
- Contact: [Org inbox]

⏱️ Chapters:
0:00 - Introduction
0:30 - [Section 1]
2:00 - [Section 2]
4:00 - Conclusion

♿ Accessibility:
✅ Captions (English)
✅ Full transcript
✅ Audio description
✅ Download enabled

📜 License:
CC BY-SA 4.0 — You may remix and share with attribution.
Attribution: Concordance Education Working Group

🔗 Links:
- Project README: [URL]
- Next video: [URL]
- Support resources: [URL]
```

---

## \ud83d\udd0d Quality Checks

### Before Publishing

- [ ] Audio clear (no background noise, normalized)
- [ ] Video sharp (1080p, no compression artifacts)
- [ ] Captions accurate (manually corrected, 100%)
- [ ] Transcript complete (timestamps, visual descriptions)
- [ ] Ethical risk note in description
- [ ] Support resources linked
- [ ] Two approvals obtained (technical + ethics)

### Screen Reader Test

- [ ] Captions readable by NVDA/JAWS
- [ ] Video player keyboard-accessible
- [ ] Transcript downloadable
- [ ] All links functional

---

## ⚡ Common Mistakes to Avoid

### Recording

- ❌ **Too fast narration** → Slow down, pause between sections
- ❌ **Small fonts** → 14pt+ terminal, 18pt+ code
- ❌ **No visual descriptions** → Say "On the left side..." not "here"
- ❌ **PII visible** → Blur names, emails, IP addresses

### Post-Production

- ❌ **Auto-captions only** → Manually correct (100% accuracy required)
- ❌ **No timestamps** → Add every 30 sec or at scene changes
- ❌ **Missing intro/outro** → Include consent, license, resources
- ❌ **No chapter markers** → Add for easier navigation

### Distribution

- ❌ **Personal account** → Use org-managed platform
- ❌ **No downloads** → Enable for offline viewing
- ❌ **Missing ethical risk note** → Required in description
- ❌ **No support resources** → Link 988 Lifeline, org inbox

---

## \ud83d\udcca Video Series Progress

### Beginner Series (30 min total)

- [ ] 01 — Quick Start (5 min) — Script ready
- [ ] 02 — Understanding Output (6 min)
- [ ] 03 — Safe vs Production (4 min)
- [ ] 04 — Reading the Placard (5 min)
- [ ] 05 — Getting Help (3 min)

### Intermediate Series (40 min total)

- [ ] 06 — Double-Slit Physics (10 min)
- [ ] 07 — Simulation Details (12 min)
- [ ] 08 — Parameter Tuning (8 min)
- [ ] 09 — Troubleshooting (6 min)

### Facilitator Series (35 min total)

- [ ] 10 — Facilitator Overview (15 min)
- [ ] 11 — Accessibility in Practice (12 min)
- [ ] 12 — Handling Distress (8 min)

---

## \ud83d\udcde Quick Contact

**Video questions?** Use org inbox (see README.md)  
**Request removal?** Within 30 days of publication  
**Report issue?** Use `.github/ISSUE_TEMPLATE/ethics_concern.md`

---

## \ud83d\udcda Resources

- **Full guide:** `videos/README.md`
- **Script template:** `videos/scripts/video_script_template.md`
- **Consent form:** `videos/consent_template.md`
- **OBS Studio:** [obsproject.com](https://obsproject.com/)
- **Whisper AI:** [github.com/openai/whisper](https://github.com/openai/whisper)

---

**Remember: Ethics first. Safety second. Quality third.**

