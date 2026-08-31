def potencia(x, n):
    if n == 0:
        return 1
    return x * potencia(x, n - 1)

if __name__ == "__main__":
    print(potencia(2, 5))  # 32
