# ============================================
# PROGRAM HASHING STRING BERBASIS OOP
# Menerapkan Konsep Subtyping di Python
# ============================================

from abc import ABC, abstractmethod
import hashlib


# ============================================
# ABSTRACT CLASS
# ============================================

class HashAlgorithm(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def hash(self, text: str) -> str:
        pass


# ============================================
# SUBTYPE / CHILD CLASS
# ============================================

class MD5Hash(HashAlgorithm):

    def __init__(self):
        super().__init__("MD5")

    def hash(self, text: str) -> str:
        return hashlib.md5(text.encode()).hexdigest()


class SHA1Hash(HashAlgorithm):

    def __init__(self):
        super().__init__("SHA1")

    def hash(self, text: str) -> str:
        return hashlib.sha1(text.encode()).hexdigest()


class SHA256Hash(HashAlgorithm):

    def __init__(self):
        super().__init__("SHA256")

    def hash(self, text: str) -> str:
        return hashlib.sha256(text.encode()).hexdigest()


class SHA512Hash(HashAlgorithm):

    def __init__(self):
        super().__init__("SHA512")

    def hash(self, text: str) -> str:
        return hashlib.sha512(text.encode()).hexdigest()


# ============================================
# CLASS MANAGER
# ============================================

class HashManager: #buat ngejalanin tugas

    def __init__(self, algorithm: HashAlgorithm):
        self.algorithm = algorithm

    def set_algorithm(self, algorithm: HashAlgorithm):
        self.algorithm = algorithm

    def generate_hash(self, text: str):
        print(f"\nMenggunakan algoritma : {self.algorithm.name}")
        print("Text asli :", text)
        print("Hash text :", self.algorithm.hash(text))


# ============================================
# POLYMORPHISM / SUBTYPING
# ============================================

def proses_hash(algorithm: HashAlgorithm, text: str):
    print(f"\n[ SUBTYPING ] {algorithm.name}")
    print(algorithm.hash(text))


# ============================================
# MAIN PROGRAM
# ============================================

if __name__ == "__main__":

    text = input("Masukkan text yang ingin di-hash : ")

    # Object manager
    manager = HashManager(MD5Hash())

    # MD5
    manager.generate_hash(text)

    # SHA1
    manager.set_algorithm(SHA1Hash())
    manager.generate_hash(text)

    # SHA256
    manager.set_algorithm(SHA256Hash())
    manager.generate_hash(text)

    # SHA512
    manager.set_algorithm(SHA512Hash())
    manager.generate_hash(text)

    # ========================================
    # CONTOH SUBTYPING
    # ========================================

    print("\n===== CONTOH SUBTYPING =====")

    proses_hash(MD5Hash(), text)
    proses_hash(SHA1Hash(), text)
    proses_hash(SHA256Hash(), text)
    proses_hash(SHA512Hash(), text)