def count_vowels(s):
    print(sum([1 if c.lower() in {"a","e","i","o","u"} else 0 for c in s]))

if __name__ == "__main__":
    count_vowels(input("Enter String: "))