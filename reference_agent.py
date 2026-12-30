class ReferenceAgent:

    def __init__(self):
        self.questions = [
            ("name", "What is your name?"),
            ("role", "What is your current role?")
        ]
        self.current_question = 0
        self.collected_data = {}
        self.started = False

    def start(self):
        self.current_question = 0
        self.collected_data = {}
        self.started = True
        return self.questions[0][1]

    def respond(self, message):
        if not self.started:
            raise RuntimeError("Conversation has not started")

        if self.is_finished():
            raise RuntimeError("Conversation has already finished")

        field, question = self.questions[self.current_question]

        self.collected_data[field] = message
        self.current_question += 1

        if self.is_finished():
            return None

        return self.questions[self.current_question][1]

    def is_finished(self):
        return self.current_question >= len(self.questions)

    def get_output(self):
        return self.collected_data.copy()