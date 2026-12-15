import ply.lex as lex

tokens = [
    'OPEN',
    'WRITE',
    'CLICK',
    'WAIT',
    'GET',
    'INTO',
    'ASK',
    'PRINT',
    'CADENA',
    'NUMERO',
    'ID',
]

t_ignore = ' \t\r'
errores_lexicos = []


def t_COMENTARIO(t):
    r'\#[^\n]*'
    pass


def t_OPEN(t):
    r'\bOPEN\b'
    return t


def t_WRITE(t):
    r'\bWRITE\b'
    return t


def t_CLICK(t):
    r'\bCLICK\b'
    return t


def t_WAIT(t):
    r'\bWAIT\b'
    return t


def t_GET(t):
    r'\bGET\b'
    return t


def t_INTO(t):
    r'\bINTO\b'
    return t


def t_ASK(t):
    r'\bASK\b'
    return t


def t_PRINT(t):
    r'\bPRINT\b'
    return t


def t_CADENA(t):
    r'\"[^\"\n]*\"'
    # Quitamos las comillas dobles de los extremos para quedarnos solo con el texto
    t.value = t.value.strip('"')
    return t


def t_NUMERO(t):
    r'[0-9]+'
    t.value = int(t.value)
    return t


def t_ID(t):
    r'[a-zA-Z_][a-zA-Z0-9_]*'
    return t


def t_salto_linea(t):
    r'\n+'
    t.lexer.lineno += len(t.value)


def t_error(t):
    errores_lexicos.append((t.lineno, f"Carácter inesperado '{t.value[0]}'"))
    t.lexer.skip(1)


lexer = lex.lex()


def separar_codigo_en_tokens(codigo):
    errores_lexicos.clear()
    lexer.lineno = 1
    lexer.input(codigo)

    lista_tokens = []
    while True:
        token = lexer.token()
        if not token:
            break
        lista_tokens.append(token)

    return lista_tokens, list(errores_lexicos)
