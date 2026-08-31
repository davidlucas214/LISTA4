def inverter(s):
    if len(s) <= 1:
        return s
    return inverter(s[1:]) + s[0]

if __name__ == "__main__":
    print(inverter("python"))  # nohtyp
