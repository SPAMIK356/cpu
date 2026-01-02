
OPCODES ={
    "NOP" : 0, 
    "ADD" : 1, 
    "SUB" : 2, 
    "SHIFTL" : 3, 
    "SHIFTR" : 4, 
    "STA" : 5, 
    "LDA" : 6,  
    "LDB" : 7, 
    "HLT" : 8, 
    "JUMP" : 9,
    "JUMPZ" : 10,
    "LDI" : 11
}

def compile(assembly : str, output : str) -> None:
    with open(assembly, 'r') as file:
        lines = file.readlines()
    with open(output, 'w') as file:

        file.write('v2.0 raw\n')

        for i, line in enumerate(lines):
            clean_code = line.split(';')[0]

            commands = clean_code.split()
            
            if len(commands) == 0:
                continue

            operator = commands[0].upper()

            byte_b = 0
            if operator in OPCODES:
                    byte_a = OPCODES[operator]                  
            else:
                print(f"No such instruction {operator} (line {i})!")
                continue
            if len(commands) == 2:
                operand = commands[1]                                
                byte_b = int(operand,0)
            
            file.write(f"{byte_a:02x} {byte_b:02x}\n")

            
compile("program.asm", "ram_program.hex")
            
        