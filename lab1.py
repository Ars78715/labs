def tokenize(expression):
    tokens = []
    i = 0
    while i < len(expression):
        char = expression[i]
        
        if char.isspace():
            i += 1
        elif char.isdigit() or char == '.':
            num_str = char
            i += 1
            while i < len(expression) and (expression[i].isdigit() or expression[i] == '.'):
                num_str += expression[i]
                i += 1
            tokens.append(float(num_str) if '.' in num_str else int(num_str))
        elif char.isalpha():
            word = char
            i += 1
            while i < len(expression) and expression[i].isalpha():
                word += expression[i]
                i += 1
            if word in ('max', 'and'):
                tokens.append(word)
            else:
                raise ValueError(f"Ошибка: неизвестное слово '{word}'")
        elif char in '+-*/()':
            tokens.append(char)
            i += 1
        elif char == ',':
            tokens.append(',')
            i += 1
        else:
            raise ValueError(f"Ошибка: неизвестный символ '{char}'")
            
    return tokens


def evaluate(expression):
    tokens = tokenize(expression)
    pos = [0] 

    def peek():
        if pos[0] < len(tokens):
            return tokens[pos[0]]
        return None

    def consume():
        token = tokens[pos[0]]
        pos[0] += 1
        return token

    def parse_logical():
        result = parse_expression()
        while peek() == 'and':
            consume()
            right = parse_expression()
            result = 1 if (bool(result) and bool(right)) else 0
        return result

    def parse_expression():
        result = parse_term()
        while peek() in ('+', '-'):
            op = consume()
            right = parse_term()
            if op == '+':
                result += right
            elif op == '-':
                result -= right
        return result

    def parse_term():
        result = parse_factor()
        while peek() in ('*', '/'):
            op = consume()
            right = parse_factor()
            if op == '*':
                result *= right
            elif op == '/':
                if right == 0:
                    raise ZeroDivisionError("Ошибка: деление на ноль!")
                result /= right
        return result

    def parse_factor():
        token = peek()
        
        if token == '+':
            consume()
            return parse_factor()
        elif token == '-':
            consume()
            return -parse_factor()
        elif token == '(':
            consume()
            result = parse_logical()
            if peek() != ')':
                raise SyntaxError("Ошибка: ожидалась закрывающая скобка ')'")
            consume()
            return result
        elif token == 'max':
            consume()
            if peek() != '(':
                raise SyntaxError("Ошибка: после 'max' ожидалась '('")
            consume()
            
            args = []
            args.append(parse_logical()) 
            
            while peek() == ',':
                consume()
                args.append(parse_logical())
                
            if peek() != ')':
                raise SyntaxError("Ошибка: ожидалась ')' после аргументов max")
            consume()
            
            return max(args)
        elif isinstance(token, (int, float)):
            consume()
            return token
        else:
            raise SyntaxError(f"Ошибка: неожиданный токен '{token}'")

    result = parse_logical()
    
    if pos[0] < len(tokens):
        raise SyntaxError("Ошибка: лишние символы в конце выражения")
        
    return result

term = input("Введите выражение: ")
try:
    print(f"Результат: {evaluate(term)}")
except Exception as error:
    print(error)