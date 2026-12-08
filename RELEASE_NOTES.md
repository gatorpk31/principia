# Principia Release Notes

Paste-ready text for App Store Connect. `npm run release` prints the section for
the version it just uploaded, so you can copy it straight into App Store Connect.

Each release gets one section, newest first. Name the actual content: specific,
countable additions show subscribers that "all future content included" is real.

---

## Every release: App Store Connect checklist

Fields that stay the same each time (only change them if something changed):

| Field | Value |
|---|---|
| App (Apple ID) | Principia, 6761139348, bundle `com.axiom38.principia` |
| Support URL | https://getprincipia.com |
| Marketing URL | https://getprincipia.com |
| Privacy Policy URL (App Information) | https://getprincipia.com/privacy |
| Copyright | 2026 Axiom 38 LLC (change the year each January) |
| Sign-in required | No (the app has no accounts) |
| Export compliance | Answered automatically (`ITSAppUsesNonExemptEncryption` is false) |
| In-App Purchases on the version page | Add none: `principia_monthly` and `principia_annual` are already approved |
| App Privacy, Age Rating, Content Rights | Unchanged unless data collection or content changes |
| Phased release | Off |
| Reset ratings | No, keep existing ratings |

Order: `npm run release` → wait for the "build has completed processing" email →
TestFlight tab: paste What to Test, install on iPhone, test → Distribution tab:
"+" new version → paste the text below → select the build → Add for Review → Submit.

---

## 1.0.6

### What's New (App Store)
115 new practice problems and a new app icon.

Free for everyone: 75 new problems in Tiers 1 and 2. Fractions, decimals, ratios, percents, negative numbers, order of operations, factors, equations, inequalities, area, the coordinate plane, unit rates, scale drawings, simple interest, and absolute value now have twice the practice.

For subscribers: 40 new geometry problems in Tier 4 — angles and parallel lines, congruence and similarity, the Pythagorean theorem, coordinate geometry, proof, circles, surface area, volume, transformations, and the triangle inequality.

New: a daily practice goal and streak on the Progress tab. Answer 10 questions a day to meet your goal, and keep your streak going one day at a time. Everything stays on your device.

Also: clearer step-by-step explanations on several existing problems, plus security and stability updates.

### Promotional Text (App Store, optional, 170 characters max)
New: 115 practice problems, a daily goal and streak, and a fresh new icon. Tiers 1 and 2 stay free; subscribe for the full path from pre-algebra to calculus.

### What to Test (TestFlight)
- Home Screen: the new icon (a gold right triangle in a circle) appears, and launching the app shows the matching splash screen.
- Progress tab: a "Today" card shows questions answered today out of 10 and your day streak.
- Answer a few practice questions (in a concept or in Mixed Review), return to Progress, and confirm the count went up.
- Tiers 1 and 2: open a few concepts and check the Practice tab has 6 questions.
- Tier 4: open any geometry concept and check the Practice tab has 6–7 questions.
- General smoke test: this build updates React Native and Expo to their latest patch releases, so open the paywall, a visualization, and the Progress tab to confirm nothing regressed.

### Review notes (App Review)
This update adds practice content, an on-device daily goal and streak, a new app icon, and updates third-party libraries to their latest patch releases. No new permissions, accounts, or data collection. Subscription products are unchanged.

To review: on first launch the app asks for a date of birth (COPPA age gate); enter any date at least 13 years ago to continue. Tiers 1 and 2 are free. Tiers 3 to 8 require the subscription, which can be tested with a Sandbox account.

---

## 1.0.5

Never released. Its content (Tier 4 pack, daily goal and streak) ships in 1.0.6.
Kept here for the record.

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
