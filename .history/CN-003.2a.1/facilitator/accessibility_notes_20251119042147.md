# Accessibility Notes: CN-003.2a.1

## Purpose

Ensure quantum interference simulations are accessible to learners with diverse needs, including visual impairments, cognitive differences, and language barriers.

---

## Nonvisual Descriptions

### Simulation Outputs

**Initial wavepacket:**
- Visual: Gaussian blob (bright center, fading edges) on left side of grid
- Nonvisual: "The wavefunction starts as a concentrated probability wave centered at position x=2, y=5, moving rightward with momentum kx=20. It's shaped like a bell curve, with most probability near the center."

**Double-slit barrier:**
- Visual: Vertical gray bar with two gaps in the middle
- Nonvisual: "A barrier at x=5 blocks most of the wave, except for two narrow openings (slits) separated by 1.5 units. The slits are each 0.4 units wide, centered vertically."

**Interference pattern:**
- Visual: Alternating bright and dark vertical stripes on right side
- Nonvisual: "After passing through the slits, the wave splits into two components. Where these components overlap, they interfere: adding where peaks align (bright fringes), canceling where peaks meet troughs (dark fringes). The result is a series of vertical bands, spaced about 0.3 units apart."

**Norm conservation output (terminal):**
```
✅ Initial norm: 1.000000
   Step 0/100: norm=1.000000
   Step 10/100: norm=1.000001
   Step 20/100: norm=0.999999
   ...
✅ Final norm: 1.000001 (drift: 1.00e-06)
```

- Nonvisual: "The terminal displays numerical checks confirming that total probability remains constant throughout the simulation. The initial norm (total probability) is 1.0, and after 100 steps, it's still 1.0 within a tiny margin of error (one millionth). This means the simulation is numerically stable."

---

## Plain Language Summaries

### What is quantum interference?

**Technical:** "Quantum interference arises when probability amplitudes (complex-valued wavefunctions) superpose and interfere constructively or destructively."

**Plain language:** "In quantum mechanics, particles behave like waves. When a wave passes through two slits, it splits into two waves. Where these waves meet, they can reinforce each other (making a bright spot) or cancel out (making a dark spot). This creates a pattern of stripes called an interference pattern."

### What does the simulation show?

**Technical:** "The simulation numerically solves the time-dependent Schrödinger equation using a split-step Fourier method with complex absorbing potentials."

**Plain language:** "The simulation shows how a quantum wave moves and splits when it encounters two narrow slits. It uses a computer to calculate the wave's behavior at each moment, checking that the math stays accurate (norm conservation checks)."

### Why is this important?

**Technical:** "Double-slit experiments are foundational to quantum mechanics, demonstrating wave-particle duality and the role of measurement."

**Plain language:** "The double-slit experiment is one of the most famous demonstrations in quantum physics. It shows that at tiny scales, particles don't behave like balls—they behave like waves. Understanding this helps us explore technologies like quantum computers and sensors."

---

## Cognitive Accessibility

### Chunking Information

Break explanations into small, digestible pieces:

1. **Setup:** "We start with a wave moving toward a barrier."
2. **Barrier:** "The barrier has two slits."
3. **Splitting:** "The wave splits as it goes through."
4. **Interference:** "The two waves meet and create a pattern."
5. **Pattern:** "The pattern has bright and dark stripes."

### Avoiding Jargon

**Replace:**
- "Wavefunction" → "probability wave"
- "Superposition" → "overlapping waves"
- "Constructive/destructive interference" → "waves adding together / waves canceling out"
- "Norm conservation" → "total probability stays constant"

### Visual Aids

Provide alternative representations:
- Printed handouts with step-by-step diagrams
- Physical models (e.g., ripple tank demonstration)
- Animated GIFs or videos with captions

---

## Language Accessibility

### Multilingual Support

- Provide Spanish translation of key terms (see handout)
- Offer translated facilitator script (if resources allow)
- Use simple English (avoid idioms, complex syntax)

### Example Translations (English → Spanish)

- "Quantum interference" → "Interferencia cuántica"
- "Double-slit experiment" → "Experimento de doble rendija"
- "Wavefunction" → "Función de onda"
- "Norm conservation" → "Conservación de la norma"

---

## Hearing Accessibility

### Captions and Transcripts

- If recording session, provide auto-generated captions (manually corrected)
- Offer transcript of facilitator script
- Use visual cues on slides (not audio-only)

### Sign Language Interpretation

- If requested, arrange ASL or local sign language interpreter
- Share script and slides in advance for interpreter prep

---

## Motor Accessibility

### Keyboard Navigation

- Ensure all interactive elements are keyboard-accessible (no mouse-only controls)
- Test with screen reader (NVDA, JAWS, VoiceOver)

### Pacing

- Provide pauses for note-taking
- Offer downloadable materials for offline review

---

## Sensory-Friendly Options

### Low-Stimulus Environment

- Reduce bright colors in plots (use grayscale or muted palettes)
- Avoid rapid animations or flashing (trigger warning for photosensitivity)
- Offer quiet room or noise-canceling headphones

### Fidget Tools

- Provide stress balls, sketch paper, or tactile objects
- Normalize fidgeting as a focus aid (trauma-informed)

---

## Assessment Alternatives

### Non-Written Options

Instead of written quizzes:
- Oral explanation
- Visual diagram or sketch
- 1-on-1 discussion

### Flexible Deadlines

- Accommodate processing differences
- Offer extensions without penalty

---

## Testing Accessibility

### Checklist

- [ ] All images have alt text
- [ ] Terminal outputs described verbally
- [ ] Plain language summary provided
- [ ] Nonvisual descriptions tested with screen reader
- [ ] Captions available for videos
- [ ] Materials available in multiple formats (PDF, HTML, plain text)

### User Testing

- Recruit testers with disabilities
- Compensate testers for time
- Iterate based on feedback

---

## Resources

### Tools

- [WAVE Web Accessibility Evaluation Tool](https://wave.webaim.org/)
- [Accessible Math Markup (MathJax)](https://www.mathjax.org/)
- [Screen Reader Testing Guide](https://webaim.org/articles/screenreader_testing/)

### Guidelines

- [WCAG 2.1 Guidelines](https://www.w3.org/WAI/WCAG21/quickref/)
- [Inclusive Teaching Practices](https://www.cast.org/impact/universal-design-for-learning-udl)

---

## Feedback

**Questions or suggestions?** Contact the org inbox (see README.md).  
We welcome feedback from learners and facilitators to improve accessibility.

---

## License

This document is licensed under **CC BY-SA 4.0**.  
You may adapt and share with attribution and same license.
