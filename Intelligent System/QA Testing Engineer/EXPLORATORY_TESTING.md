# Exploratory Testing Protocol

## Purpose
Scripted test cases se bahar safe, thoughtful user behavior explore karke unknown defects discover karna.

## Session charter
Har session se pehle yeh record karo:
- Feature aur user journey
- Exploration mission / question
- Build, environment aur launch configuration
- Allowed test data aur safety boundaries
- Time budget aur completion/stop condition

## Exploration heuristics
- Normal user flow ko end-to-end follow karo.
- Rapid, repeated aur out-of-order interactions try karo.
- Empty, invalid, boundary aur unusually long inputs try karo.
- Loading ke dauran navigation, close/reopen aur retry behavior observe karo.
- Offline, timeout aur recoverable failure states ko safe test environment mein simulate karo.
- Keyboard-only navigation, focus order aur window resize inspect karo.
- State transitions aur previous screen par wapas aane ka behavior check karo.

## Defect capture
Har issue ke liye exact steps, preconditions, expected/actual result, reproducibility, severity rationale, screenshot/log reference aur build identity record karo.

Exploratory testing destructive nahi honi chahiye. Production data modify, user files delete, external accounts change ya security controls bypass na karo.