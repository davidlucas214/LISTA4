def soma_digitos(n):
    if n < 10:
        return n
    return n % 10 + soma_digitos(n // 10)

if __name__ == "__main__":
    print(soma_digitos(12345))  # 15
