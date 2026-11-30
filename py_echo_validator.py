def echo_validator(text: str) -> bool:
    """Comprueba si el texto es un palíndromo solo con letras."""
    # Filtramos solo caracteres alfabéticos y los pasamos a minúsculas
    cleaned = "".join(char.lower() for char in text if char.isalpha())

    # Comparamos la cadena limpia con su versión invertida
    return cleaned == cleaned[::-1]


if __name__ == "__main__":
    print(echo_validator("Anita lava la tina"))               # True
    print(echo_validator("A man, a plan, a canal: Panama!"))  # True
    print(echo_validator("RaceCar"))                          # True
    print(echo_validator("   123!@#  "))                      # True
    print(echo_validator(""))                                 # True
    print(echo_validator("hello"))                            # False
    print(echo_validator("race a car"))                       # False
