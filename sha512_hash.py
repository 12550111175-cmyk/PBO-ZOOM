import hashlib
from hash_algorithm import HashAlgorithm


class SHA512Hash(HashAlgorithm):

    def hash_text(self, text: str) -> str:
        return hashlib.sha512(text.encode()).hexdigest()

    def get_name(self) -> str:
        return "SHA512"