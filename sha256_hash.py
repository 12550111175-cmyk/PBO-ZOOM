import hashlib
from hash_algorithm import HashAlgorithm


class SHA256Hash(HashAlgorithm):

    def hash_text(self, text: str) -> str:
        return hashlib.sha256(text.encode()).hexdigest()

    def get_name(self) -> str:
        return "SHA256"