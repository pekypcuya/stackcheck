balanced = [
    '(((([{}]))))',
    '[([])((([[[]]])))]{()}',
    '{{[()]}}',
]
unbalanced = [
    '}{}',
    '{{[(])]}}',
    '[[{())}]',
]

for s in balanced:
    assert check_brackets(s) == 'Сбалансированно', s
for s in unbalanced:
    assert check_brackets(s) == 'Несбалансированно', s

print('Все тесты пройдены')