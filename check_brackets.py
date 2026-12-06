from Stack import Stack

def check_brackets(sequence: str) -> str:
    pairs = {')': '(', ']': '[', '}': '{'}
    stack = Stack()

    for char in sequence:
        if char in '([{':
            stack.push(char)
        elif char in ')]}':
            if stack.is_empty():
                return 'Несбалансированно'
            if stack.pop() != pairs[char]:
                return 'Несбалансированно'

    return 'Сбалансированно' if stack.is_empty() else 'Несбалансированно'


if __name__ == '__main__':
    user_input = input('Введите строку со скобками: ')
    print(check_brackets(user_input))