# codegen.py
from parser import parser

temp_count = 0
label_count = 0

def new_temp():
    global temp_count
    temp_count += 1
    return f"t{temp_count}"

def new_label():
    global label_count
    label_count += 1
    return f"L{label_count}"

def generate_code(node):
    if node[0] == 'program':
        _, name, stmts = node
        code = []
        for stmt in stmts:
            code += generate_code(stmt)
        return code

    elif node[0] == 'declare':
        _, var, expr = node
        expr_code, result = generate_code(expr)
        return expr_code + [f"{var} = {result}"]

    elif node[0] == 'assign':
        _, var, expr = node
        expr_code, result = generate_code(expr)
        return expr_code + [f"{var} = {result}"]

    elif node[0] == 'binop':
        _, op, left, right = node
        left_code, left_res = generate_code(left)
        right_code, right_res = generate_code(right)
        temp = new_temp()
        return left_code + right_code + [f"{temp} = {left_res} {op} {right_res}"], temp

    elif node[0] == 'val':
        return [], str(node[1])

    elif node[0] == 'cond':
        _, op, left, right = node
        return [], f"{left} {op} {right}"

    elif node[0] == 'if':
        _, cond, stmts = node
        cond_code, cond_res = generate_code(cond)
        label_true = new_label()
        label_end = new_label()
        code = cond_code + [f"if {cond_res} goto {label_true}"]
        code += [f"goto {label_end}", f"{label_true}:"]
        for s in stmts:
            code += generate_code(s)
        code += [f"{label_end}:"]
        return code

    elif node[0] == 'print':
        _, var = node
        return [f"print {var}"]

def compile_program(source):
    ast = parser.parse(source)
    if not ast:
        return None
    code = generate_code(ast)
    print("\n=== Intermediate / Assembly Code ===")
    for line in code:
        print(line)
    return code

if __name__ == "__main__":
    program = '''
    int main() {
        int a = 5;
        int b = 10;
        int c = a + b;
        if (c > 10) {
            print(c);
        }
    }
    '''
    compile_program(program)
