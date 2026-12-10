# UI Inspection Standards

## Visual checks
- Correct screen and controls render hon.
- No blank/white screen, missing assets, clipped text, overlap ya unexpected scrolling.
- Alignment, spacing, typography, contrast aur control states consistent hon.
- Loading, empty, success, error aur disabled states understandable hon.
- Window resize aur supported display scaling par layout usable rahe.

## Interaction checks
- Click target, hover/focus/pressed/disabled states expected behavior dein.
- Keyboard focus visible aur logical ho.
- Input labels, validation messages aur error feedback clear hon.
- Navigation, close/reopen aur repeated actions stable hon.

## Desktop Qt / WebEngine checks
Jab applicable hon, Qt WebEngine page load, JavaScript errors, WebChannel communication, frontend/backend round trip, app responsiveness aur Debug/Release behavior inspect karo.

## Evidence
Actual running app se screenshots capture karo. Screen size/build identity note karo. Sensitive data redact karo. Mockups ya generated images ko live runtime proof na samjho.