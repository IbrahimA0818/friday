import json
import sys
import time

import brain
import router

# no model name = keyword baseline
model = sys.argv[1] if len(sys.argv) > 1 else None

with open("router_eval.json") as f:
    cases = json.load(f)

passed = 0
start = time.time()

for case in cases:
    if model:
        tool, args = brain.route(case["input"], model)
    else:
        tool, args = router.route(case["input"])

    expected = (case["expected_tool"], case["expected_args"])

    if (tool, args) == expected:
        passed += 1
    else:
        print(f"FAIL: {case['input']!r}")
        print(f"   expected {expected}, got {(tool, args)}")

average = (time.time() - start) / len(cases)
print(f"{model or 'keywords'}: {passed}/{len(cases)} passed, {average:.2f}s per case")