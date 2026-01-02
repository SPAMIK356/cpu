; 97 - iterator variable
; 98 - CURRENT_STEP variable
; 99 - MAX_IT variable
; 100 - n-2 variable, init value = 0
; 101 - n-1 variable, init value = 1
; 102 - temp variable

LDI 1
STA 97

LDI 12 
STA 99 ; creating MAX_IT

LDI 1
STA 101 ; Creating n-1 variable

LDI 0 ; reseting A register

SUB 99 ; Checking if we reached MAX_IT
JUMPZ 40 ; If yes, jumping to halt

LDA 100 ;Loading n-2 var
ADD 101 ; adding n-1 var to it

STA 102 ; Saving to temp

LDA 101 ; Loading n-1
STA 100 ; Making it n-2

LDA 102 ; Loading temp
STA 101 ; Saving it to n-1

LDA 98 ; Loading iteration
ADD 97 ; adding iterator
STA 98 ; Saving iteration

JUMP 14 ; Jumping to iteration check

HLT ; Halting program