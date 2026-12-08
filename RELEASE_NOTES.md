# Principia Release Notes

Paste-ready text for App Store Connect. `npm run release` prints the section for
the version it just uploaded, so you can copy it straight into App Store Connect.

Each release gets one section, newest first. Name the actual content: specific,
countable additions show subscribers that "all future content included" is real.

---

## 1.0.6

### What's New (App Store)
75 new practice problems in the free tiers. Fractions, decimals, ratios, percents, negative numbers, order of operations, factors, equations, inequalities, area, the coordinate plane, unit rates, scale drawings, simple interest, and absolute value now have twice the practice — free for everyone. Clearer step-by-step explanations on several existing problems, plus security and stability updates.

### What to Test (TestFlight)
- Tiers 1 and 2: open a few concepts and check the Practice tab has 6 questions.
- Answer some new questions, then confirm they appear in Mixed Review and count toward the Today goal.
- General smoke test: this build updates React Native and Expo to their latest patch releases, so open the paywall, a visualization, and the Progress tab to confirm nothing regressed.

### Review notes (App Review)
This update adds free practice content and updates third-party libraries to their latest patch releases. No new permissions, accounts, or data collection. Subscription products are unchanged.

---

## 1.0.5

### What's New (App Store)
40 new geometry practice problems in Tier 4 — angles and parallel lines, congruence and similarity, the Pythagorean theorem, coordinate geometry, proof, circles, surface area, volume, transformations, and the triangle inequality now have roughly twice the practice.

New: a daily practice goal and streak on the Progress tab. Answer 10 questions a day to meet your goal, and keep your streak going one day at a time. Everything stays on your device.

### What to Test (TestFlight)
- Progress tab: a "Today" card shows questions answered today out of 10 and your day streak.
- Answer a few practice questions (in a concept or in Mixed Review), return to Progress, and confirm the count went up.
- Tier 4: open any geometry concept and check the Practice tab has 6–7 questions.

### Review notes (App Review)
This update adds practice content and an on-device daily goal and streak. No new permissions, accounts, or data collection. Subscription products are unchanged.

---

## 1.0.4

### What's New (App Store)
42 new practice problems across Tier 3 — linear equations, systems, exponents, functions, and domain and range now have roughly twice the practice. New problems feed Mixed Review automatically. Also: clearer terms and privacy policy.

### What to Test (TestFlight)
- Tier 3 concepts have 6–7 practice questions each.
- Mixed Review on the Progress tab draws from the new questions.

### Review notes (App Review)
This update adds practice content and corrects our Terms and Privacy Policy, which previously mentioned Android and Google Play. Principia is iOS only. Subscription products are unchanged. No login is required to review the app.
