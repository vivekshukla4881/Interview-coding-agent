from .executor import Executor

class Judge:
    @staticmethod
    def run_tests(code, tests, func_name):
        results = []
        for t in tests:
            try:
                output = Executor.run(code, func_name, t["input"])
                results.append({"input": t["input"], "expected": t["output"], "got": output})
            except Exception as e:
                results.append({"error": str(e)})
        return results
