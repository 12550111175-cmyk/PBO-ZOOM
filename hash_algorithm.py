from abc import ABC, abstractmethod


class HashAlgorithm(ABC):
    """
    Abstract Base Class untuk semua algoritma hashing.
    """

    @abstractmethod
    def hash_text(self, text: str) -> str:
        pass

    @abstractmethod
    def get_name(self) -> str:
        pass