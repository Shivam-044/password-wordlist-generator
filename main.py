import itertools
import sys

def generate_passwords(chars, min_len, max_len, limit, filename):
    count = 0

    try:
        with open(filename, "w") as f:
            for length in range(min_len, max_len + 1):
                for combo in itertools.product(chars, repeat=length):
                    password = "".join(combo)
                    f.write(password + "\n")
                    count += 1

                    # Progress display
                    if count % 1000 == 0:
                        print(f"{count} passwords generated...")

                    # Limit check
                    if limit and count >= limit:
                        print("\nLimit reached. Stopping generation.")
                        return count

        return count

    except Exception as e:
        print("Error:", e)
        sys.exit()


def main():
    print("=== Password Wordlist Generator ===")

    chars = input("Enter characters (e.g. abc123): ")
    min_len = int(input("Enter minimum length: "))
    max_len = int(input("Enter maximum length: "))
    limit = int(input("Enter max number of passwords (0 for no limit): "))

    file_type = input("Choose file type (.txt / .dat): ").strip()
    if file_type not in [".txt", ".dat"]:
        print("Invalid file type. Defaulting to .txt")
        file_type = ".txt"

    filename = "passwords" + file_type

    print("\nGenerating passwords...\n")

    total = generate_passwords(chars, min_len, max_len, limit, filename)

    print(f"\nDone! {total} passwords saved in {filename}")


if __name__ == "__main__":
    main()