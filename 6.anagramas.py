def anagramas(s):
    if len(s) <= 1:
        return [s]
    resultado = []
    for i, letra in enumerate(s):
        restante = s[:i] + s[i+1:]
        for sub in anagramas(restante):
            resultado.append(letra + sub)
    return resultado

if __name__ == "__main__":
    print(anagramas("abc"))
    # ['abc', 'acb', 'bac', 'bca', 'cab', 'cba']
