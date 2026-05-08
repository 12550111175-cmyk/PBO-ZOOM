import hashlib
from hash_algorithm import HashAlgorithm


class SHA1Hash(HashAlgorithm):

    def hash_text(self, text: str) -> str:
        return hashlib.sha1(text.encode()).hexdigest()

    def get_name(self) -> str:
        return "SHA1"