from ply.lex import lex as lex
import codecs
import os

# Definir palabras reservadas

reservadas = {
    # instrucciones
    'imprimir': 'PRINT',
    
    # condicionales
    'si': 'IF',
    'siNoSi': 'ELSEIF',
    'siNo': 'ELSE',
    'segun': 'SWITCH',
    'caso': 'CASE',
    'deOtroModo': 'DEFAULT',

    # bucles
    'para': 'FOR',
    'mientras': 'WHILE',
    'hacer': 'DO',
    'paraCada': 'FOREACH',
    'en': 'IN',

    # tipos de datos
    'nulo': 'NULL',
    'int': 'INT',
    'float': 'FLOAT',
    'string': 'STRING',
    'bool': 'BOOL',
    'arreglo': 'ARRAY',
    'true': 'TRUE',
    'false': 'FALSE',

    # DDL
    'crear': 'CREATE',
    'alterar': 'ALTER',
    'tirar': 'DROP',
    'tabla': 'TABLE',
    'baseDeDatos': 'DATABASE',
    'donde': 'WHERE',

    # DML
    'insertar': 'INSERT',
    'actualizar': 'UPDATE',
    'leer': 'LEER',
    'borrar': 'DELETE',
    'valores': 'VALUES'
}

# Definir tokens

tokens = ['NUM', 'VAR', 'STR', 'ASG', 'OP', 'SUM',
          'SUB', 'MUL', 'DIV', 'COM', 'LPAR', 'RPAR',
          'LCOR', 'RCOR', 'LLLAV', 'RLLAV'] + list(reservadas.values())

# Definir las reglas de los tokens

t_ignore = ' \t\r'

t_ASG = r'='
t_SUM = r'\+'
t_SUB = r'-'
t_MUL = r'\*'
t_DIV = r'/'

t_COM = r'\,'

t_LPAR = r'\('
t_RPAR = r'\)'
t_LCOR = r'\['
t_RCOR = r'\]'
t_LLLAV = r'\{'
t_RLLAV = r'\}'



def t_VAR(t):
    r'[a-zA-Z_][a-zA-Z0-9_]*'
    t.type = reservadas.get(t.value, 'VAR')
    return t

def t_FLOAT(t):
    r'\d+\.\d+'
    t.value = float(t.value)
    return t

def t_NUM(t):
    r'\d+'
    t.value = int(t.value)
    return t

def t_STR(t):
    r"\'[^']+\'"
    # 1:-1 quita las comillas
    t.value = t.value[1:-1]
    return t

def t_newline(t):
    r'\n+'
    t.lexer.lineno += len(t.value)

def t_error(t):
    print(f'Error lexico: {t.value[0]}')
    t.lexer.skip(1)

codigo = open('test.txt').read().strip()

def analizar_lexico(codigo):

    lexer = lex()
    lexer.input(codigo)
    tokens = []

    while True:
        tok = lexer.token()
        if not tok:
            break
        tokens.append(tok)
    return tokens

L = analizar_lexico(codigo)

for l in L:
    print(l)
