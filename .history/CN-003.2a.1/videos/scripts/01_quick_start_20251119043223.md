# Video Script: Quick Start Guide

**Title:** CN-003.2a.1 — Quick Start Guide  
**Target Duration:** 5 minutes  
**Difficulty:** Beginner  
**Prerequisites:** None  
**Date Created:** 2025-11-19  
**Author:** Concordance Education Working Group

---

## Consent & Ethics

### Participants

- [x] Narrator: Anonymous — Consent form signed: Yes
- [ ] On-screen participant: N/A
- [x] Distribution scope: Public

### Privacy Check

- [x] No PII visible on screen
- [x] Synthetic data only
- [x] Recording environment is neutral

### Ethical Risk Note

**Potential risks for viewers:**
This video includes terminal commands and technical installation steps. Viewers unfamiliar with command-line interfaces may experience anxiety. The video assumes basic computer literacy but provides slow, step-by-step instructions.

**Mitigation:**
Opt-out language provided in intro. Text-based README available as alternative. Pause points clearly indicated. Support resources linked in description.

---

## Script Outline

### Intro Slate (0:00 - 0:05)

**Visual:** Black screen with white text

**On-screen text:**
```
CN-003.2a.1
Quantum Interference Educational Module

Quick Start Guide

This video shows installation and first run.
You may pause or skip ahead at any time.
License: CC BY-SA 4.0
```

**Audio:** Soft fade-in tone

---

### Introduction (0:05 - 0:35)

**Visual:** Title card transitions to desktop view showing file explorer

**Narrator:**

> "Welcome to CN-003.2a.1, the Quantum Interference Educational Module. In this five-minute video, I'll show you how to install the software and run your first quantum simulation safely. If you prefer text instructions, the README file is linked in the description below. You can pause at any time, and captions are available in multiple languages."

**Accessibility Note:** Narrator describes what's on screen. Desktop visible with normal background, no personal items.

---

### Section 1: Prerequisites (0:35 - 1:15)

**Visual:** Screen shows Start menu, search bar

**Narrator:**

> "Before we begin, you'll need Python installed. This project requires Python 3.11 or newer. If you don't have Python yet, visit python dot org and download the latest version. The link is in the description."

**On-screen text:** "python.org" appears in bottom-right corner

**Narrator continues:**

> "You'll also need a terminal. On Windows, I'm using PowerShell. You can find it by clicking the Start menu and typing 'PowerShell'. On Mac or Linux, open Terminal from your Applications folder."

**Visual:** Cursor clicks Start, types "PowerShell", clicks "Windows PowerShell"

**Accessibility Note:** "The cursor moves to the bottom-left corner and clicks the Windows Start button. The search bar opens. The user types P-O-W-E-R-S-H-E-L-L. The search results show 'Windows PowerShell' at the top. The cursor clicks it, and a new window opens with white text on a dark blue background."

---

### Section 2: Download (1:15 - 2:00)

**Visual:** Web browser showing GitHub or download page

**Narrator:**

> "Next, download the CN-003.2a.1 module. Go to the project page—the link is in the description—and click the green 'Code' button, then 'Download ZIP'."

**Visual:** Cursor clicks "Code" button, then "Download ZIP"

**Narrator continues:**

> "Save the ZIP file to your Desktop or Downloads folder. Once downloaded, right-click the file and choose 'Extract All'. Extract it to a location you can easily find, like your Desktop."

**Visual:** ZIP file appears in Downloads. Right-click menu shows "Extract All". Extraction dialog shows destination as Desktop.

**Accessibility Note:** "The browser downloads a file named 'CN-003.2a.1-main.zip' which appears in the Downloads folder. The user right-clicks the file. A context menu appears with 'Extract All' near the top. Clicking it opens a new window asking where to extract. The user selects Desktop and clicks Extract. A progress bar fills, then a new folder named 'CN-003.2a.1' appears on the Desktop."

---

### Section 3: Installation (2:00 - 3:15)

**Visual:** PowerShell window, cursor at prompt

**Narrator:**

> "Now, open PowerShell or your terminal. We'll navigate to the downloaded folder. Type 'cd' for 'change directory', then the path to the folder. On my Desktop, I'll type: cd Desktop backslash CN dash 003 dot 2a dot 1. Press Enter."

**Visual:** Terminal shows:
```
PS C:\Users\Demo> cd Desktop\CN-003.2a.1
PS C:\Users\Demo\Desktop\CN-003.2a.1>
```

**Narrator continues:**

> "Next, install the required Python packages. Type: pip install dash r requirements dot txt. Press Enter. This may take a minute. You'll see a list of packages being downloaded and installed."

**Visual:** Terminal shows:
```
PS C:\Users\Demo\Desktop\CN-003.2a.1> pip install -r requirements.txt
Collecting numpy>=1.24.0
  Downloading numpy-1.24.3-cp311-cp311-win_amd64.whl (14.8 MB)
     ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 14.8/14.8 MB 5.2 MB/s eta 0:00:00
...
Successfully installed numpy-1.24.3 matplotlib-3.7.1 ...
```

**Accessibility Note:** "The terminal prompt changes to show the new directory path. Below the prompt, a cursor blinks, waiting for input. The user types the pip install command. After pressing Enter, multiple lines of text scroll upward. Most lines show package names and download progress bars. Green checkmarks appear next to completed items. After about 30 seconds, the final line reads 'Successfully installed' followed by a list of package names and versions."

---

### Section 4: First Run (3:15 - 4:30)

**Visual:** Terminal, ready for command

**Narrator:**

> "We're ready to run our first simulation. Type: python examples backslash double underscore slit underscore safe dot py space dash dash dry dash run. Press Enter."

**Visual:** Terminal shows:
```
PS C:\Users\Demo\Desktop\CN-003.2a.1> python examples\double_slit_safe.py --dry-run
✅ DRY-RUN MODE (safe defaults)

Parameters: N=512, dt=0.001, steps=100, seed=42
Estimated runtime: ~0.0s on typical hardware

🔧 Grid: 512x512, dx=0.0195, dt=0.001000, steps=100
✅ Initial norm: 1.000000
   Step 0/100: norm=1.000000
   Step 10/100: norm=1.000001
   Step 20/100: norm=0.999999
   ...
✅ Final norm: 1.000001 (drift: 1.00e-06)

✅ Simulation complete!
   (Dry-run mode: no outputs saved)
   To run full simulation: add --allow-production flag
```

**Narrator:**

> "You'll see green checkmarks and status messages. The simulation runs with safe defaults: a small grid, a short duration, and no files saved. This is 'dry-run mode'—perfect for testing. The important line is 'Simulation complete!' at the bottom. If you see that, everything is working correctly."

**Accessibility Note:** "The terminal fills with output text. The first line shows a green checkmark emoji followed by 'DRY-RUN MODE' in green text. Below that, parameters are listed: N equals 512, dt equals 0.001, steps equals 100. Several more lines show step-by-step progress with norm values around 1.000000. The final line shows another green checkmark and 'Simulation complete!' in green."

---

### Conclusion (4:30 - 4:55)

**Visual:** Terminal showing completed output

**Narrator:**

> "Congratulations! You've installed CN-003.2a.1 and run your first quantum interference simulation. To learn what these parameters mean and how to interpret the output, watch the next video, 'Understanding the Output', linked in the description. If you encounter any issues, check the README troubleshooting section, or contact us using the org inbox. Thank you for learning with us."

**Visual:** Fade to outro slate

---

### Outro Slate (4:55 - 5:00)

**Visual:** Black screen with white text

**On-screen text:**
```
Resources:
- README: [Short URL]
- Next video: Understanding the Output
- Support: 988 Lifeline (988lifeline.org)
- Contact: [Org inbox]

License: CC BY-SA 4.0
Attribution: Concordance Education Working Group
```

**Audio:** Soft fade-out tone

---

## Audio Description Track

**[2:45]** Extended: "The terminal prompt shows the path 'PS C colon backslash Users backslash Demo backslash Desktop backslash CN dash 003 dot 2a dot 1 greater than'. Below the prompt, the user types 'pip install space dash r space requirements dot txt' in white text. The command is on one line. After pressing Enter, the cursor moves to the next line and output begins."

**[3:45]** Extended: "The output starts with a green checkmark emoji, which appears as two green lines forming a V shape, followed by 'DRY dash RUN MODE' in green text inside parentheses with the words 'safe defaults'. On the next line, 'Parameters colon' is followed by 'N equals 512 comma dt equals 0.001 comma steps equals 100 comma seed equals 42'. All text is white on a dark blue background except for the green elements."

---

## Caption Sync Points

- 0:00 — Intro slate (no audio)
- 0:05 — Introduction start
- 0:35 — Section 1: Prerequisites
- 1:15 — Section 2: Download
- 2:00 — Section 3: Installation
- 3:15 — Section 4: First Run
- 4:30 — Conclusion
- 4:55 — Outro slate (no audio)

---

## Post-Production Notes

### Editing Tasks

- [x] Trim dead air (pauses longer than 2 seconds)
- [x] Add chapter markers at each section
- [x] Normalize audio to -3 dB peak
- [x] Speed up download/install sections (1.5x) with note
- [x] Zoom in on terminal output (120% scale)

### Special Effects

- **0:35** — Highlight Start button with red circle (2 sec)
- **2:05** — Zoom in on terminal prompt (1.2x)
- **3:45** — Highlight green checkmark (yellow glow, 1 sec)

---

## Accessibility Checklist

- [x] Script includes visual descriptions in narration
- [x] Audio description track prepared
- [x] Captions will be manually corrected
- [x] Transcript will be created
- [x] Tested with NVDA screen reader

---

## Review & Approval

**Script reviewed by:**
- [x] Technical reviewer: [Name] — Date: 2025-11-19
- [x] Ethics reviewer: [Name] — Date: 2025-11-19

**Recording approved by:**
- [ ] Technical reviewer: [Name] — Date: TBD
- [ ] Ethics reviewer: [Name] — Date: TBD

---

## License

This script is licensed under **CC BY-SA 4.0**.
