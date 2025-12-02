import json
from engine.judge import Judge
from engine.hints import HintGenerator
from engine.smart_advisor import SmartCodeAdvisor

problem = json.load(open("problems/two_sum.json"))
advisor = SmartCodeAdvisor()

print("Problem:", problem["title"])
print(problem["description"])

user_code = input("\nWrite your solution:\n")

print("\nRunning tests…")
results = Judge.run_tests(user_code, problem["tests"], "two_sum")

print("\nTest Results:")
print(results)

print("\nHint:")
print(HintGenerator.get_hint(problem))

print("\nAdditional Feedback:")
print(advisor.generate_feedback(user_code, problem))
