// push constant 10
@10
D=A
@SP
A=M
M=D
@SP
M=M+1
// push constant 10
@10
D=A
@SP
A=M
M=D
@SP
M=M+1
// eq
@SP
AM=M-1
D=M
A=A-1
D=M-D
@TRUE.0
D;JEQ
@SP
A=M-1
M=0
@END.1
0;JMP
(TRUE.0)
@SP
A=M-1
M=-1
(END.1)
// if-goto IGUAL
@SP
AM=M-1
D=M
@TesteParte2$IGUAL
D;JNE
// push constant 0
@0
D=A
@SP
A=M
M=D
@SP
M=M+1
// goto FIM
@TesteParte2$FIM
0;JMP
// label IGUAL
(TesteParte2$IGUAL)
// push constant 1
@1
D=A
@SP
A=M
M=D
@SP
M=M+1
// label FIM
(TesteParte2$FIM)
