class HashManager:
    """
    Class untuk mengelola berbagai algoritma hashing.
    """

    def __init__(self):
        self.algorithms = {}

    def register_algorithm(self, algorithm):
        self.algorithms[algorithm.get_name().lower()] = algorithm

    def show_algorithms(self):
        print("Algoritma yang tersedia:")
        for name in self.algorithms:
            print(f"- {name.upper()}")

    def generate_hash(self, algorithm_name: str, text: str):
        algorithm = self.algorithms.get(algorithm_name.lower())

        if not algorithm:
            raise ValueError("Algoritma tidak ditemukan!")

        return algorithm.hash_text(text)