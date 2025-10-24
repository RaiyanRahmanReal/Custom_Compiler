# parser.py
import ply.yacc as yacc
from lexer import tokens

# Abstract syntax tree (AST) nodes
def p_program(p):
    '''program : INT ID LPAREN RPAREN LBRACE stmt_list RBRACE'''
    p[0] = ('program', p[2], p[6])

def p_stmt_list(p):
    '''stmt_list : stmt_list stmt
                 | stmt'''
    if len(p) == 3:
        p[0] = p[1] + [p[2]]
    else:
        p[0] = [p[1]]

def p_stmt(p):
    '''stmt : declaration
            | assignment
            | if_stmt
            | print_stmt'''
    p[0] = p[1]

def p_declaration(p):
    '''declaration : INT ID ASSIGN expression SEMI'''
    p[0] = ('declare', p[2], p[4])

def p_assignment(p):
    '''assignment : ID ASSIGN expression SEMI'''
    p[0] = ('assign', p[1], p[3])

def p_if_stmt(p):
    '''if_stmt : IF LPAREN condition RPAREN LBRACE stmt_list RBRACE'''
    p[0] = ('if', p[3], p[6])

def p_print_stmt(p):
    '''print_stmt : PRINT LPAREN ID RPAREN SEMI'''
    p[0] = ('print', p[3])

def p_expression(p):
    '''expression : expression PLUS expression
                  | expression MINUS expression
                  | expression TIMES expression
                  | expression DIVIDE expression'''
    p[0] = ('binop', p[2], p[1], p[3])

def p_expression_value(p):
    '''expression : NUMBER
                  | ID'''
    p[0] = ('val', p[1])

def p_condition(p):
    '''condition : ID GT NUMBER
                 | ID LT NUMBER'''
    p[0] = ('cond', p[2], p[1], p[3])

def p_error(p):
    if p:
        print(f"Syntax error at token {p.type}, line {p.lineno}")
    else:
        print("Syntax error at EOF")

parser = yacc.yacc()

# For testing
if __name__ == "__main__":
    code = '''
    int main() {
        int a = 5;
        int b = 10;
        int c = a + b;
        if (c > 10) {
            print(c);
        }
    }
    '''
    result = parser.parse(code)
    print(result)
