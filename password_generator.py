import secrets
import string


def generate_password(length: int = 16, use_symbols: bool = True) -> str:
    """Generate a cryptographically strong random password."""
    alphabet = string.ascii_letters + string.digits
    if use_symbols:
        alphabet += "!@#$%^&*()-_=+"
    return "".join(secrets.choice(alphabet) for _ in range(length))


def main() -> None:
    print("=== Password Generator ===")
    raw_len = input("Password length (default 16): ").strip()
    length = int(raw_len) if raw_len.isdigit() and int(raw_len) >= 4 else 16

    sym_choice = input("Include symbols? (y/n, default y): ").strip().lower()
    use_symbols = sym_choice != "n"

    password = generate_password(length=length, use_symbols=use_symbols)
    print(f"\nGenerated Password: {password}")


if __name__ == "__main__":
    main()
