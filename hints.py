from .smart_advisor import SmartCodeAdvisor

class HintGenerator:
    @staticmethod
    def get_hint(problem):
        advisor = SmartCodeAdvisor()
        return advisor.give_hint(problem)
