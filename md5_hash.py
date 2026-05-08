import hashlib
from hash_algorithm import HashAlgorithm


class MD5Hash(HashAlgorithm):

    def hash_text(self, text: str) -> str:
        return hashlib.md5(text.encode()).hexdigest()

    def get_name(self) -> str:
        return "MD5"