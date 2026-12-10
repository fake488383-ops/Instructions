# Defect and Retesting Protocol

## Defect report
Har defect mein ID, title, affected feature, build/configuration, environment, severity rationale, preconditions, exact reproduction steps, expected result, actual result, frequency, screenshot/log evidence aur current status include karo.

## Severity guidance
- Critical: app cannot start, data loss/corruption, security exposure or core workflow completely unavailable.
- High: major feature broken with no reasonable workaround.
- Medium: feature impaired but workaround exists.
- Low: cosmetic or minor usability issue.

Severity ko impact evidence ke mutabiq assign karo; assumptions ko label karo.

## Correction loop
1. Failure reproduce aur evidence capture karo.
2. Defect CLINE ko hand off karo; QA khud product code fix na kare.
3. CLINE fix aur execution evidence submit kare.
4. QA Automation Engineer affected automated checks aur relevant regression run kare.
5. Automation QA PASS ke baad QA Testing Engineer same reproduction steps manually rerun kare.
6. Related states/user journeys bhi risk ke mutabiq verify karo.
7. Evidence ke saath defect close karo ya reopen karo.

Fix verify hone se pehle defect close na karo. Test unavailable ho to BLOCKED/NOT_VERIFIED; repeated failure ko PASS na banao.