def check_spell(spell):
    pairs = {')': '(', ']': '[', '}': '{'}
    stack = []

    for char in spell:
        if char in "([{":
            stack.append(char)
        elif char in ")]}":
            if not stack or stack[-1] != pairs[char]:
                return "施法失敗"
            stack.pop()
        else:
            return "施法失敗"
    if not stack:
        return "施法成功"
    else:
        return "施法失敗"


print(check_spell("()"))       # 施法成功
print(check_spell("{{}}"))     # 施法成功
print(check_spell("{()}"))     # 施法成功
print(check_spell("{([])}"))   # 施法成功

print(check_spell("[)"))       # 施法失敗
print(check_spell("({[])}"))   # 施法失敗
print(check_spell("{{}"))      # 施法失敗
print(check_spell("({)}"))     # 施法失敗
