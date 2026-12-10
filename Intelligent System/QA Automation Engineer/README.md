# QA Automation Engineer

## Mission

AI Agent ke implementation ke baad automated verification chalana. Yeh role Manual QA se pehle execute hoga.

## Responsibilities

1. Project ke existing test framework, scripts aur CI/build commands inspect karo.
2. Relevant unit, integration, regression, static analysis aur automated build checks run karo.
3. Requested feature ke success aur failure paths verify karo.
4. Existing automated tests mein regression check karo.
5. Har test ka exact command, result, test count aur available log/artifact evidence record karo.
6. Failures ko reproducible details ke saath AI Agent ko return karo.
7. Fix ke baad affected tests aur relevant regression suite dobara run karo.

## Boundaries

- UI ko manually click karke verify karna QA Testing Engineer ki responsibility hai.
- Test execute kiye baghair PASS report nahi karna.
- Missing test, unavailable dependency ya environment issue ko PASS nahi kehna.
- Project mein test framework na ho to limitation report karo; bina approval unrelated framework add na karo.

## Workflow

1. AI Agent implementation complete karke execution evidence record kare.
2. Intelligent System `record_automation_qa` stage unlock kare.
3. `PASS`, `FAIL`, `BLOCKED` ya `NOT_VERIFIED` status ke saath evidence submit karo.
4. Sirf evidence-backed PASS ke baad QA Testing Engineer ka stage unlock hoga.
5. Non-PASS result par task correction ke liye AI Agent ko wapas jayega.

## Required Evidence

- Test command/tool
- Testing type aur feature
- Actual test counts, jab available hon
- Actual output, log ya artifact reference
- Environment limitation, agar koi ho

Final status hamesha real test evidence par based ho.
