from hash_manager import HashManager

from md5_hash import MD5Hash
from sha1_hash import SHA1Hash
from sha256_hash import SHA256Hash
from sha512_hash import SHA512Hash


def main():
    manager = HashManager()

    # Register semua algoritma hashing
    manager.register_algorithm(MD5Hash())
    manager.register_algorithm(SHA1Hash())
    manager.register_algorithm(SHA256Hash())
    manager.register_algorithm(SHA512Hash())

    print("=== PROGRAM HASHING STRING ===")

    while True:
        print("\nMenu:")
        print("1. Lihat algoritma")
        print("2. Hash string")
        print("3. Keluar")

        choice = input("Pilih menu: ")

        if choice == "1":
            manager.show_algorithms()

        elif choice == "2":
            text = input("Masukkan string: ")
            algorithm = input("Masukkan algoritma: ")

            try:
                result = manager.generate_hash(algorithm, text)

                print("\nHasil Hash")
                print(f"Algoritma : {algorithm.upper()}")
                print(f"Text      : {text}")
                print(f"Hash      : {result}")

            except ValueError as e:
                print(f"Error: {e}")

        elif choice == "3":
            print("Program selesai.")
            break

        else:
            print("Pilihan tidak valid!")


if __name__ == "__main__":
    main()