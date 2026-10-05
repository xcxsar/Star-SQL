import ply.yacc as yacc
from analisis_lexico import tokens, analizador
import codecs

consultas_count = 0

precedence = (
    ('left','SUM', 'SUB'),
    ('left', 'MUL','DIV'),
    ('right','LPAR','RPAR','ASG')
)

def p_programa(p):
    ''' programa : lista_consultas '''
    print(f"Análisis completado exitosamente. Consultas válidas procesadas: {consultas_count}")

def p_lista_consultas(p):
    ''' lista_consultas : consulta
                        | lista_consultas consulta '''
    pass

# ---- INSTRUCCIONES DDL (BASES DE DATOS) ----
def p_consulta_ddl_bd(p):
    ''' consulta : USE DATABASE STR PUNTO_COMA
                 | CREATE DATABASE STR PUNTO_COMA
                 | DROP DATABASE STR PUNTO_COMA '''
    global consultas_count
    consultas_count += 1
    print(f"[{p[1]}] Base de Datos: {p[3]}")

# ---- INSTRUCCIONES DDL (TABLAS) ----
def p_consulta_ddl_tabla(p):
    ''' consulta : CREATE TABLE STR LLLAV definiciones RLLAV PUNTO_COMA
                 | ALTER TABLE STR LLLAV definiciones_alter RLLAV PUNTO_COMA
                 | RENAME TABLE STR FLECHA STR PUNTO_COMA
                 | TRUNCATE TABLE STR PUNTO_COMA
                 | DROP TABLE STR PUNTO_COMA '''
    global consultas_count
    consultas_count += 1
    print(f"[{p[1]}] Tabla afectada: {p[3]}")

# ---- INSTRUCCIONES DML ----
def p_consulta_dml_leer(p):
    ''' consulta : SELECT TABLE STR PUNTO_COMA '''
    global consultas_count
    consultas_count += 1
    print(f"[LEER] Tabla: {p[3]}")

def p_consulta_dml_insertar(p):
    ''' consulta : INSERT VAR STR LLLAV definiciones_valores RLLAV PUNTO_COMA '''
    global consultas_count
    consultas_count += 1
    print(f"[INSERTAR] en Tabla: {p[3]}")

def p_consulta_dml_actualizar(p):
    ''' consulta : UPDATE STR LLLAV definiciones_valores RLLAV VAR LLLAV definiciones_valores RLLAV PUNTO_COMA '''
    global consultas_count
    consultas_count += 1
    print(f"[ACTUALIZAR] Tabla: {p[2]}")

def p_consulta_dml_borrar(p):
    ''' consulta : DELETE VAR STR LLLAV definiciones_valores RLLAV PUNTO_COMA '''
    global consultas_count
    consultas_count += 1
    print(f"[BORRAR] en Tabla: {p[3]}")

# ---- REGLAS INTERNAS PARA LLAVES {} Y ASIGNACIONES ----

def p_definiciones(p):
    ''' definiciones : STR DOS_PUNTOS tipo_dato
                     | definiciones COM STR DOS_PUNTOS tipo_dato 
                     | definiciones STR DOS_PUNTOS tipo_dato '''
    pass

def p_definiciones_alter(p):
    ''' definiciones_alter : STR FLECHA STR
                           | definiciones_alter COM STR FLECHA STR '''
    pass

def p_definiciones_valores(p):
    ''' definiciones_valores : STR DOS_PUNTOS valor
                             | definiciones_valores COM STR DOS_PUNTOS valor '''
    pass

def p_tipo_dato(p):
    ''' tipo_dato : INT
                  | STRING
                  | DECIMAL
                  | BOOL '''
    pass

def p_valor(p):
    ''' valor : NUM
              | STR
              | VAR '''
    pass

# ---- ARITMÉTICA BÁSICA ----
def p_consulta_aritmetica(p):
    ''' consulta : expresion PUNTO_COMA '''
    pass

def p_expresion_operacion(p):
    ''' expresion : expresion SUM expresion
                  | expresion SUB expresion
                  | expresion MUL expresion
                  | expresion DIV expresion '''
    pass

def p_expresion_agrupacion(p):
    ''' expresion : LPAR expresion RPAR '''
    pass

def p_expresion_valor(p):
    ''' expresion : NUM
                  | VAR '''
    pass

# ---- MANEJO DE ERRORES ----
def p_error(p):
    if p:
        print(f"Error sintáctico en '{p.value}' (Línea: {p.lineno}).")
    else:
        print("Error sintáctico: fin de entrada inesperado.")

# Construcción del parser
parser = yacc.yacc()

if __name__ == '__main__':
    try:
        with open('test.ssql', 'r', encoding='utf-8') as f:
            cadena = f.read().strip()
            
        print(f"Evaluando código:\n{'-'*30}\n{cadena}\n{'-'*30}")
        # ¡La variable analizador por fin existe y se la pasamos aquí!
        result = parser.parse(cadena, lexer=analizador)
    except FileNotFoundError:
        print("El archivo 'test.ssql' no fue encontrado.")