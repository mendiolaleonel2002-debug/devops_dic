import sys
from generator.password_generator import generate_password


def main():
    print("=" * 30)
    print("Password Generator")
    print("=" * 30)

    if len(sys.argv) < 2:
        print("Uso: python main.py <longitud>")
        return

    try:
        length = int(sys.argv[1])
    except ValueError:
        print("Error: la longitud de la contraseña debe ser un número")
        return
    if length < 8:
        print("La contraseña debe tener un mínimo de 8 caracteres")
        return

    password = generate_password(length)
    print("Contraseña:", password)


if __name__ == "__main__":
    main()
