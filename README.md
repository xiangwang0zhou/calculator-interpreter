It a tiny parser for caculater
I:lexer
    Input -> "10+1*24.5"
    lexer -> "[(10,number),(+,plus),(1,number)(*,star)(24.5,number)],"
    ast