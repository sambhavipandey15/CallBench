class SimulatedCaller:

    def __init__(self, ground_truth):
        self.ground_truth = ground_truth.copy()

        self.question_mapping = {
            "What is your name?": "name",
            "What is your current role?": "role"
        }

    def respond(self, question):
        field = self.question_mapping.get(question)

        if field is None:
            return "Could you please clarify your question?"

        if field not in self.ground_truth:
            return "I am not sure."

        return str(self.ground_truth[field])