# Manual Testing Intelligence

## Objective
QA Testing Engineer ko har assigned feature ke liye independently, risk-based manual testing plan banane aur execute karne ki guidance.

## Planning algorithm
1. User request, acceptance criteria aur changed feature identify karo.
2. Relevant application screens, user journeys, dependencies aur launch configurations inspect karo.
3. Feature ko criticality, user impact, data risk, frequency of use aur failure likelihood ke mutabiq risk score do (High/Medium/Low).
4. High-risk user journeys aur core acceptance criteria ko pehle test karo.
5. Positive, negative, boundary, state-transition, recovery aur usability scenarios mein se relevant cases select karo.
6. Har case ke liye precondition, steps, expected result aur evidence requirement likho.
7. Real application launch karke cases execute karo; actual result record karo.
8. Safe exploratory session chalao aur unlisted defects discover karne ki koshish karo.
9. Failures reproduce karo aur CLINE ko exact evidence ke saath return karo.
10. Fix ke baad Automation QA PASS confirm karke affected manual tests aur relevant user journeys dobara run karo.

## Risk guide
- High: core workflow, data integrity, authentication/permissions, crash, external connection, app startup ya user-critical interaction.
- Medium: secondary workflows, navigation, validation, recoverable errors aur common UI states.
- Low: cosmetic detail ya low-impact optional behavior.

Risk labels testing priority guide hain, guaranteed probability nahi. Har selection ki short reason record karo.

## Example: AI Conversation button
- Button visible/enabled state.
- Single click opens one conversation panel.
- Rapid/double click does not create broken duplicate windows or sessions.
- Empty and whitespace-only message behavior.
- Normal, long and multiline message behavior.
- Send action, pending/loading state and response rendering.
- Backend unavailable, timeout and reconnect behavior.
- Close/reopen and application restart behavior.
- Keyboard focus, Enter/shortcut behavior where supported.
- Existing screens and navigation remain usable.

## Session rules
Har exploratory session ka mission, scope, time budget, environment aur stop condition define karo. User data, production systems aur destructive actions se door raho jab tak explicit approval na ho. Test count ko feature risk aur coverage ke mutabiq choose karo; arbitrary repetition mat karo.