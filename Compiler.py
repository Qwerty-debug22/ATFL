'''
compiler for Renjaize Dinamling (.RD).
'''

import sys 
import os

#read args
program_filepath = sys.argv[1]

print("[CMD] Parsing")

###
### Tokenize
###

program_lines = []
with open(program_filepath, "r") as f:
    program_lines = [
        line.strip()
        for line in f.readlines()
    ]

    program = []
    for line in program_lines:
        parts = line.split(" ")
        opcode = parts[0]

        if opcode == "":
            continue
        
        #store opcode token
        program.append(opcode)
    
        #handle each opcode
        if opcode == "PUSH":
            # expecting number
            number = int(parts[1])
            program.append (number)
        elif opcode == "PRINT":
            #read string literal
            program.append ("string_literal")
        elif opcode == "JUMP.EQ.0":
            #Read label
            label = parts[1]
            program.append (label)
        elif opcode == "JUMP.GT.0":
            #Read label
            label = parts[1]
            program.append (label)
        
   
    '''
    book keep string literals.
    '''
    string_literals = []
    for ip in range(len(program)):
        if  program[ip] == "Print":
            string_literal = program[ip-1]
            string_literals.append(string_literal)
    ''''
    compile to assembly
    '''

    asm_filepath = os.path.splitext(program_filepath)[:-4] + ".asm"
    out = open(asm_filepath, "w")
   
    out.write(""";----header----
                bits 64
                default rel;
              """)
        
out.write(""";----variables----
section .bss
read_number resq 1 ; 64 bits integer = 8 bytes
""")

out.write(""";----constants----
section .data
read_format db "id", 0 ; the format string for scanf
""")

for i, string_literal in enumerate(string_literals):
    out.write(f'string_literal_{i} db "{string_literal}", 0\n')

out.write(""";----Empty Points----
section .text
global main
extern ExitProcess
extern printf
extern scanf
          
main:   
\tPush rbp
\tMov rbp, rsp
\tSub rsp, 32     
""")


ip = 0
while ip < len(program):
    opcode = program[ip]
    ip += 1

    if opcode.endswith(":"):
        out.write(f";---label---\n")
        out.write(f"{opcode}\n")
    elif opcode == "PUSH":
        number = program[ip]
        ip += 1
        
        out.write(f"\t;---PUSH---\n")
        out.write(f"\tPush {number}\n")

    elif opcode == "POP":
        out.write(f"\t;---POP---\n")
        out.write(f"\tPop\n")
    
    elif opcode == "ADD":
        out.write(f"\t;---ADD---\n")
        out.write("\tPop rax\n")
        out.write("\tADD qword [rsp], rax\n")
    
    elif opcode == "SUB":
        out.write(f"\t;---SUB---\n")
        out.write("\tPop rax\n")
        out.write("\tSUB qword [rsp], rax\n")   
    
    elif opcode == "PRINT":
         string_literal = program[ip]
         ip += 1

         out.write(f"\t;---PRINT---\n")
         out.write(f";\tLEA rcx, string_literal-{string_literals.index}\n")
         out.write("XOR eax, eax\n")
         out.write("\tCall printf\n")

    elif opcode == "READ":
         out.write(f"\t;---READ---\n")
         out.write(f"; NOT IMPLEMENTED\n")

    elif opcode == "JUMP.EQ.0":  
        label = program[ip]
        ip += 1

        out.write(f"\t;---JUMP.EQ.0---\n")
        out.write(f"\tCMP qword [rsp], 0\n") 
        out.write(f"\tJE {label}\n")

    elif opcode == "JUMP.GT.0":
        label = program[ip]
        ip += 1

        out.write(f"\t;---JUMP.GT.0---\n")
        out.write(f"\tCMP qword [rsp], 0\n") 
        out.write(f"\tJG {label}\n")

    elif opcode == "HALT":
        out.write(f"\t;---HALT---\n")
        out.write(f"\tJMP EXIT_LABEL\n")

    out.write("EXIT_LABEL:\n")
    out.write("\tMov rax\n")
    out.write("\tCall ExitProcess\n")


out.close()

print("[CMD] Assembling")
os.system(f"nasm -f elf64 {asm_filepath}")
print("[CMD] Linking")
os.system(f"gcc -o {asm_filepath[:-4] + '.exe'} {asm_filepath[:-3]+'o'}")

print("[CMD] Running")
os.system(f"./{asm_filepath[:-4] + '.exe'}")