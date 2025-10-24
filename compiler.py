# compiler.py
# === Mini Compiler Main Driver ===

from lexer import lexer        # Import lexer from lexer.py
from parser import parser       # Import parser from parser.py
from codegen import generate_code  # Import code generator function

# ---------- MAIN LOGIC ----------
if __name__ == "__main__":
    # Example program to compile
    source_code = """
    int main() {
        int a = 5;
        int b = 10;
        int c = a + b;
        if (c > 10) {
            print(c);
        }
    }
    """

    print("===== LEXICAL ANALYSIS =====")
    lexer.input(source_code)
    for tok in lexer:
        print(tok)

    print("\n===== SYNTAX ANALYSIS =====")
    parse_result = parser.parse(source_code)
    print("Parse Tree / Result:", parse_result)

    print("\n===== CODE GENERATION =====")
    machine_code = generate_code(parse_result)
    print(machine_code)
