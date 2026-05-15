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
        
    #read program
    print(program)
        