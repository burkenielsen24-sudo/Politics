# Facilitator Script: Quantum Interference Workshop

**Module:** CN-003.2a.1  
**Duration:** 60-90 minutes  
**Format:** In-person or hybrid  
**Materials:** Laptop/projector, printed placards, handouts

---

## Pre-Session Setup (15 minutes before)

### Materials Checklist

- [ ] Test `double_slit_safe.py --dry-run` on presentation laptop
- [ ] Print and post session placard (see `assets/placard_template.pdf`)
- [ ] Prepare one-page handouts (see `assets/handout_one_page.pdf`)
- [ ] Queue support resources (see `support_resources.md`)
- [ ] Test screen reader if needed for accessibility

### Room Setup

- [ ] Ensure seating allows easy exit (opt-out friendly)
- [ ] Test projection visibility from all seats
- [ ] Provide fidget tools or sketch paper (optional, trauma-informed)
- [ ] Post "Questions Welcome" sign

---

## Opening (5 minutes)

### 1. Welcome and Opt-Out

**Script:**

> "Welcome! Today we'll explore quantum interference through interactive simulations. This session is voluntary—you may step out at any time without explanation. If you prefer not to engage visually, I'll provide verbal descriptions."

**Key points:**
- State opt-out explicitly at start
- Avoid pressure or public callouts
- Offer private viewing option for 1-on-1 follow-up

### 2. Read Placard Aloud

**Script:**

> "Before we begin, I'll read our session placard: [Read placard text from `assets/placard_template.pdf`]. These simulations are pedagogical models, not metaphysical claims. We encourage critical questions."

**Why this matters:**
- Sets boundaries and expectations
- Prevents misinterpretation as "proof" of quantum mysticism
- Establishes scientific rigor and humility

---

## Main Demonstration (30-40 minutes)

### 3. Context and Motivation (5 min)

**Talking points:**
- Double-slit experiment as canonical quantum phenomenon
- Difference between visualization and measurement
- Why computational modeling helps (and its limits)

**Accessibility note:**
- Describe setup verbally: "Imagine a wave approaching two narrow slits..."
- Avoid assuming visual comprehension

### 4. Live Simulation (15 min)

**Run the script:**

```bash
python double_slit_safe.py --dry-run
```

**Narration:**
- "We're starting with safe defaults: small grid, short run."
- Point out norm conservation checks in terminal output
- Explain CAP (complex absorbing potential) prevents edge artifacts

**Pause for questions** after each key output (initial norm, step progress, final norm).

### 5. Parameter Exploration (10 min)

**Optional variations** (if time permits):

```bash
# Vary slit separation (requires code edit)
# Vary momentum (requires code edit)
```

**Facilitate discussion:**
- "What do you predict if we increase slit separation?"
- "How might changing momentum affect the interference pattern?"

**Avoid:**
- Running production mode without prior discussion
- Claiming "this proves" anything beyond the model's assumptions

### 6. Critical Reflection (10 min)

**Prompt questions:**
- "What assumptions are baked into this simulation?"
- "What can't this model tell us?"
- "How might we misuse or misinterpret these visualizations?"

**Facilitator guidance:**
- Affirm uncertainty and skepticism
- Redirect metaphysical claims to scientific scope
- Provide references for deeper reading (see handout)

---

## Closing (10 minutes)

### 7. Q&A and Resources

**Open floor for questions.** If a question requires sensitive response (e.g., personal trauma related to science education), offer to follow up privately.

**Distribute handouts:**
- One-page plain language summary
- Local support resources (if trauma-informed context applies)
- Contact for org inbox (no personal emails)

### 8. Thank and Reiterate Opt-Out

**Script:**

> "Thank you for participating. As a reminder, all materials are available for review, and you may contact us privately with questions or concerns."

---

## Accessibility Notes

### Nonvisual Descriptions

**For screen reader users or visually impaired participants:**

- "The initial wavepacket appears as a Gaussian blob moving from left to right."
- "As it encounters the double slits, the wavefunction splits into two components."
- "The interference pattern emerges as alternating bright and dark fringes on the detection screen."
- "Norm conservation is shown numerically in the terminal: initial norm 1.000000, final norm 1.000001, drift 1e-06."

### Plain Language Alternatives

**For non-technical audiences:**

- Replace "wavefunction" with "probability wave"
- Explain "norm conservation" as "total probability stays constant"
- Use everyday analogies (water waves, sound waves) cautiously, noting limits

### Low-Bandwidth Option

**If projection fails or internet unavailable:**

- Use pre-rendered images from `examples/sample_outputs/`
- Walk through printed handout step-by-step

---

## Trauma-Informed Principles

### Why Trauma-Informed Facilitation?

Science education can trigger anxiety, shame, or past negative experiences. Trauma-informed practices create safer learning environments.

### Key Practices

1. **Opt-outs:** Never require participation or public sharing
2. **Non-shaming language:** Avoid "you should know" or "this is obvious"
3. **Pacing:** Check in regularly; slow down if participants seem overwhelmed
4. **Support resources:** Provide local crisis contacts (see `support_resources.md`)
5. **Private alternatives:** Offer 1-on-1 or asynchronous review options

### Red Flags to Watch For

- Participant withdraws suddenly (respect privacy, don't pursue)
- Visible distress (offer break, private check-in)
- Repeated requests to end session (honor immediately)

**If a participant discloses trauma:** Listen without fixing, provide support resources, follow up privately only if they consent.

---

## Common Questions and Responses

### Q: "Does this prove consciousness causes collapse?"

**A:** "This simulation models wavefunction evolution, not measurement. Interpretations of quantum mechanics (like consciousness-based theories) are philosophical debates beyond the scope of this model. We encourage exploring those ideas, but this particular simulation doesn't settle them."

### Q: "Can I use this for my [blog/video/class]?"

**A:** "Yes! The code is MIT licensed, and documentation is CC BY-SA 4.0. Please include attribution and the license notice. If you plan to adapt it, review the ethical guidelines in CONTRIBUTING.md."

### Q: "Why so many safety checks?"

**A:** "Quantum simulations can consume significant compute resources and energy. We default to small, fast runs to prevent accidental waste and to make the code accessible to learners with limited hardware."

---

## Post-Session Follow-Up

### Collect Feedback (Optional)

- Anonymous survey or comment box
- Ask: "What worked? What didn't? What would help next time?"

### Share Materials

- Upload session recording (with consent) to org-managed platform
- Provide download link for scripts and handouts
- Include contact for org inbox (no personal emails)

### Legal and Privacy

- Do not share participant identities without explicit consent
- Redact any personal data from feedback before archiving
- Follow org data retention policies

---

## Maintainer Contact

**Questions or concerns?** Use the org inbox (documented in README.md).  
Do not include personal contact info in public materials.

---

## License

This facilitator script is licensed under **CC BY-SA 4.0**.  
You may adapt and share with attribution and same license.
