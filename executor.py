class Executor:
    @staticmethod
    def run(code: str, func_name: str, test_input: dict):
        local_scope = {}
        exec(code, {}, local_scope)
        func = local_scope[func_name]
        return func(**test_input)
