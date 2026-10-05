from ply.lex import lex as lex

# Definir palabras reservadas

reservadas = {
    'bd': 'DATABASE',
    'tabla': 'TABLE',
    
    # DDL
    'crear': 'CREATE',
    'usar': 'USE',
    'alterar': 'ALTER',
    'renombrar': 'RENAME',
    'truncar': 'TRUNCATE',
    'eliminar': 'DROP',

    # DML
    'leer': 'SELECT',
    'insertar': 'INSERT',
    'actualizar': 'UPDATE',
    'borrar': 'DELETE',
    'en': 'EN',
    'de': 'DE',
    'donde': 'DONDE',
    'establecer': 'SETE',

    # variables
    'var': 'DECL',

    # tipos de datos
    'nulo': 'NULL',
    'entero': 'INT',
    'decimal': 'DECIMAL',
    'cadena': 'STRING',
    'bool': 'BOOL',
    'true': 'TRUE',
    'false': 'FALSE',
}

# Definir tokens

tokens = [
    'NUM', 'STR', 'VAR', 'ASG', 
    'PUNTO_COMA', 'DOS_PUNTOS', 'FLECHA', 'COM', 
    'LLLAV', 'RLLAV',
    'SUM', 'SUB', 'MUL', 'DIV', 'LPAR', 'RPAR'
] + list(reservadas.values())

# Definir las reglas de los tokens

t_ignore = ' \t\r'

t_PUNTO_COMA = r';'
t_DOS_PUNTOS = r':'
t_FLECHA = r'->'
t_COM = r'\,'
t_LLLAV = r'\{'
t_RLLAV = r'\}'

t_ASG = r'='
t_SUM  = r'\+'
t_SUB  = r'-'
t_MUL  = r'\*'
t_DIV  = r'/'
t_LPAR = r'\('
t_RPAR = r'\)'

def t_ignore_COMMENT(t):
    r'\#.*'
    pass

def t_VAR(t):
    r'[a-zA-Z_][a-zA-Z0-9_]*'
    t.type = reservadas.get(t.value, 'VAR')
    return t

def t_NUM(t):
    r'\d+\.\d+|\d+'
    t.value = float(t.value) if '.' in t.value else int(t.value)
    return t

def t_STR(t):
    r"\'[^']+\'"
    t.value = t.value[1:-1]
    return t

def t_newline(t):
    r'\n+'
    t.lexer.lineno += len(t.value)

def t_error(t):
    print(f'Error léxico: Caracter inesperado "{t.value[0]}" en la línea {t.lexer.lineno}')
    t.lexer.skip(1)

analizador = lex()