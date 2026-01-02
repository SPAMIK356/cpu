#Signal_Outputs
NOP_SIGNAL = 0 #No operation

IR_IN = 2**0 #Lets in an instruction from bus

MAR_IN  = 2**1 #MAR register lets in adress

RAM_LOAD = 2**2 #Load RAM value from adress, stored in MAR
RAM_STORE = 2**3 #Store value from bus to RAM

REG_A_IN = 2**4 #Accumulator register store from bus
REG_A_OUT = 2**5 #Move value from Accumulator to bus

# ALU operations

# Encoded in 6 and 7 bit (SSSIIIIIIIX SEEEVEEEN)
# 00 - adition
# 01 - substraction
# 10 - shift left
# 11 - shift right
ALU_OP_ADD = 0 #basically all bits 0, therefore 6-7 bits are also 0
ALU_OP_SUB = 2**6 # turning on 6th bit, resulting in 01 sequence
ALU_OP_LSHIFT = 2**7 # turning on 7th bit, resulting in  10 sequence
ALU_OP_RSHIFT = 2**6 | 2**7 # turning on 6th and 7th bit, resulting in 11 sequence

ALU_OUT = 2**8 #Output from ALU to bus

REG_B_IN = 2**9 #Save datat from bus to register b

PC_JUMP = 2**10 #Trigers jump operation

PC_ENABLE = 2**11 #Ticks PC
PC_OUT = 2**12 # Lets data out of PC to bus

CU_COUNTER_RESET = 2**13 #Resets counter
HALT = 2**14 #GG WP 
FLAG_IN = 2**15 #Saves flag to ALU register

#OPCODES
NOP = 0 #
ADD = 1 #
SUB = 2 #
SHIFTL = 3 #
SHIFTR = 4 #
STA = 5 #
LDA = 6 # 
LDB = 7 #
HLT = 8 #
JUMP = 9
JUMPZ = 10
LDI = 11 #

ROM_SIZE = 256 #Size in bytes
rom_data = [0] * ROM_SIZE #Actual rom

FETCH = [
        PC_OUT | MAR_IN,
         PC_ENABLE,
         RAM_LOAD | IR_IN
         ]

def assemble_instruction(opcode : int, steps : list, zero_flag = 0) -> None:
    steps = FETCH+steps
    for n, step in enumerate(steps):
        shifted_zf = zero_flag << 7
        shifted_opcode = opcode << 3
        adress = (shifted_zf) | (shifted_opcode) | n
        rom_data[adress] = step
        if zero_flag == 0:
            adress = (1 << 7) | (opcode << 3) | n
            rom_data[adress] = step
def compile(path_to_file : str):
    with open(path_to_file, 'w') as file:
        file.write('v2.0 raw\n')
        
        hex_strings = [f"{d:04x}" for d in rom_data]

        lines = [' '.join(hex_strings[i:i+4]) for i in range(0, len(hex_strings),4)]

        string = '\n'.join(lines)
        
        file.write(string)
            
            



if __name__ == "__main__":

    # PART I, tech functions
    # NOP Instruction. Just doing nothing, reseting the clock
    NOP_I = [
        NOP_SIGNAL,
        CU_COUNTER_RESET
    ]
    assemble_instruction(NOP,NOP_I)

    HLT_I = [
        HALT
    ]
    assemble_instruction(HLT, HLT_I)
    # PART II, RAM MANIPULATIONS
    #LDA, loading value from address to REG A
    LDA_I = [
        PC_OUT | MAR_IN, #Loading operand's address from PC to MAR
        PC_ENABLE, #Step
        RAM_LOAD | MAR_IN, #Loading address (operand) into MAR
        RAM_LOAD | REG_A_IN, #Loading value from address to A REG
        CU_COUNTER_RESET #Reset
    ]
    assemble_instruction(LDA, LDA_I)

    #LDB, loading value from address to REG B
    LDB_I = [
        PC_OUT | MAR_IN, #Loading operand's address from PC to MAR
        PC_ENABLE, #Step
        RAM_LOAD | MAR_IN, #Loading address (operand) into MAR
        RAM_LOAD | REG_B_IN, #Loading value from address to B REG
        CU_COUNTER_RESET #Reset
    ]
    assemble_instruction(LDB, LDB_I)

    #LDI, loads value (operand) to REG A
    LDI_I = [
        PC_OUT | MAR_IN, #Loading operand's address from PC to MAR
        PC_ENABLE, #Step
        RAM_LOAD | REG_A_IN, #Loading value (operand) directly to REG A
        CU_COUNTER_RESET #Reset
    ]
    assemble_instruction(LDI, LDI_I)

    #STA, stores data from REG A to address (operand) in RAM
    STA_I = [
        PC_OUT | MAR_IN, #Loading operand's address from PC to MAR
        PC_ENABLE, #Step
        RAM_LOAD | MAR_IN, #Load operand into MAR
        REG_A_OUT | RAM_STORE, #Storing data from REG A to RAM
        CU_COUNTER_RESET #Reset
    ]
    assemble_instruction(STA,STA_I)

    

    # PART III, ALU
    # There I won't use CU_COUNTER_RESET because counter in CU is 3-bit, counts from 0 to 7 (8 steps).
    # Fetch is 3 steps, arifmethic operation is 5 steps. Therefore it doesn't need reset

    # ADD, adding value from address (operand) to data in REG A
    ADD_I = [
        PC_OUT | MAR_IN, #Loading operand's address from PC to MAR
        PC_ENABLE, #Step
        RAM_LOAD | MAR_IN, #Load adress (operand) into MAR
        RAM_LOAD | REG_B_IN, #Load data from adress to REG B
        ALU_OP_ADD | ALU_OUT | REG_A_IN | FLAG_IN # Summing up REG A and REG B, saving to REG A
    ]
    assemble_instruction(ADD, ADD_I)

    SUB_I = [
        PC_OUT | MAR_IN, #Loading operand's address from PC to MAR
        PC_ENABLE, #Step
        RAM_LOAD | MAR_IN, #Load adress (operand) into MAR
        RAM_LOAD | REG_B_IN, #Load data from adress to REG B
        ALU_OP_SUB | ALU_OUT | REG_A_IN | FLAG_IN # Substracting REG B from REG A, saving to REG A
    ]
    assemble_instruction(SUB, SUB_I)

    SHIFTL_I = [
        PC_OUT | MAR_IN, #Loading operand's address from PC to MAR
        PC_ENABLE, #Step
        RAM_LOAD | MAR_IN, #Load adress (operand) into MAR
        RAM_LOAD | REG_B_IN, #Load data from adress to REG B
        ALU_OP_LSHIFT | ALU_OUT | REG_A_IN | FLAG_IN#Shifting REG A on REG B bits left, saving to REG A 
    ]
    assemble_instruction(SHIFTL, SHIFTL_I)

    SHIFTR_I = [
        PC_OUT | MAR_IN, #Loading operand's address from PC to MAR
        PC_ENABLE, #Step
        RAM_LOAD | MAR_IN, #Load adress (operand) into MAR
        RAM_LOAD | REG_B_IN, #Load data from adress to REG B
        ALU_OP_RSHIFT | ALU_OUT | REG_A_IN | FLAG_IN #Shifting REG A on REG B bits right, saving to REG A 
    ]
    assemble_instruction(SHIFTR, SHIFTR_I)


    # PART IV, PC manipulations

    JUMP_I = [
        PC_OUT | MAR_IN, #Loading operand's address from PC to MAR
        RAM_LOAD | PC_JUMP | PC_ENABLE, #Loading address (operand) to PC and jumping
        CU_COUNTER_RESET # Reset
    ]
    assemble_instruction(JUMP, JUMP_I)


    #Setting all instructions for JUMPZ to just count up
    assemble_instruction(JUMPZ, [PC_ENABLE,
                                 CU_COUNTER_RESET], 0)
    JUMPZ_I = [
        PC_OUT | MAR_IN, #Loading operand's address from PC to MAR
        PC_ENABLE, #Step
        RAM_LOAD | PC_JUMP | PC_ENABLE, #Loading address (operand) to PC and jumping
        CU_COUNTER_RESET # Reset
    ]
    #Then overwrighting all cases, where Z is 1 to actual jump
    assemble_instruction(JUMPZ, JUMPZ_I, 1)

    compile("basic_instruction_set.hex")
