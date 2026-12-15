import ply.yacc as yacc
from lexer_webflow import errores_lexicos, lexer, tokens

errores_sintacticos = []


def p_programa(p):
    'programa : sentencias'
    p[0] = p[1]


def p_sentencias_varias(p):
    'sentencias : sentencias sentencia'
    p[0] = p[1] + [p[2]]


def p_sentencias_una(p):
    'sentencias : sentencia'
    p[0] = [p[1]]


def p_sentencia_OPEN(p):
    'sentencia : OPEN CADENA'
    p[0] = {'accion': 'OPEN', 'argumentos': [p[2]], 'linea': p.lineno(1)}


def p_sentencia_WRITE(p):
    'sentencia : WRITE CADENA valor'
    p[0] = {'accion': 'WRITE', 'argumentos': [p[2], p[3]], 'linea': p.lineno(1)}


def p_sentencia_CLICK(p):
    'sentencia : CLICK CADENA'
    p[0] = {'accion': 'CLICK', 'argumentos': [p[2]], 'linea': p.lineno(1)}


def p_sentencia_WAIT(p):
    'sentencia : WAIT NUMERO'
    p[0] = {'accion': 'WAIT', 'argumentos': [p[2]], 'linea': p.lineno(1)}


def p_sentencia_GET(p):
    'sentencia : GET CADENA INTO ID'
    p[0] = {'accion': 'GET', 'argumentos': [p[2], p[4]], 'linea': p.lineno(1)}


def p_sentencia_ASK_simple(p):
    'sentencia : ASK CADENA INTO ID'
    p[0] = {'accion': 'ASK', 'argumentos': [p[2], None, p[4]], 'linea': p.lineno(1)}


def p_sentencia_ASK_con_dato(p):
    'sentencia : ASK CADENA valor INTO ID'
    p[0] = {'accion': 'ASK', 'argumentos': [p[2], p[3], p[5]], 'linea': p.lineno(1)}


def p_sentencia_PRINT(p):
    'sentencia : PRINT valor'
    p[0] = {'accion': 'PRINT', 'argumentos': [p[2]], 'linea': p.lineno(1)}


def p_valor_cadena(p):
    'valor : CADENA'
    p[0] = {'tipo': 'literal', 'dato': p[1]}


def p_valor_variable(p):
    'valor : ID'
    p[0] = {'tipo': 'variable', 'dato': p[1]}


def p_error(p):
    if p is None:
        errores_sintacticos.append((None, 'Fin de archivo inesperado o programa vacío'))
    else:
        errores_sintacticos.append((p.lineno, f"Error de sintaxis cerca de '{p.value}'"))


parser = yacc.yacc(write_tables=False, debug=False)


def traducir_codigo_a_pasos(codigo):
    # Reiniciamos errores y contador de líneas para analizar el programa desde cero
    errores_lexicos.clear()
    errores_sintacticos.clear()
    lexer.lineno = 1

    sentencias = parser.parse(codigo, lexer=lexer)

    if errores_lexicos:
        return None, 'lexico', list(errores_lexicos)
    if errores_sintacticos or sentencias is None:
        return None, 'sintactico', list(errores_sintacticos)

    return sentencias, 'ok', []
