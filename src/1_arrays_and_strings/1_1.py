# Реализуйте алгоритм, определяющий, все ли символы в строке встречаются только один раз.
# А если при этом запрещено использовать дополнительные стркутуры данных?


# Pattern - скорее не паттерн, а перебор и доп память для проверки
def solution(array: str) -> bool:
    seen = set()
    for s in array:
        if s in seen:
            return False
        seen.add(s)
    
    return True
# Time O(n)
# Space O(n)

# тоже самое но всегда полный O(n) Time and Space
def solution(array: str) -> bool:
    return len(set(array)) == len(array)


# Pattern - побитовый сдвиг
def solution(array: str) -> bool:
    mask = 0
    for char in array:
        val = ord(char) - ord("a")
        bit = 1 << val
        if mask & bit:
            return False
        mask |= bit
    return True
# Time O(n)
# Space O(1)
