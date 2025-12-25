class MistakeMemory:
    def __init__(self):
        self.mistakes = {}

    def record(self, mistake_type):
        self.mistakes[mistake_type] = self.mistakes.get(mistake_type, 0) + 1

    def get(self):
        return self.mistakes

    def frequent(self, mistake_type, threshold=2):
        return self.mistakes.get(mistake_type, 0) >= threshold
