def eh_palindromo(s):
    s = s.lower().replace(" ", "")
    if len(s) <= 1:
        return True
    if s[0] != s[-1]:
        return False
    return eh_palindromo(s[1:-1])

if __name__ == "__main__":
    print(eh_palindromo("arara"))   # True
    print(eh_palindromo("Ana"))     # True
    print(eh_palindromo("python"))  # False
