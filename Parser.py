from Types import Token, TokenType, Statement, Expression, BinaryExpression, UnaryExpression, NumberExpression


class Parser:
    def __init__(self,tokens:list[Token])->None:
        self.__tokens= tokens
        self.__current=0

    def __is_at_end(self,offset=0)->bool:
        return self.__tokens[self.__current+offset].type==TokenType.EOF

    def __peek(self,offset=0)->Token:
        if not self.__is_at_end(offset):
            return self.__tokens[self.__current+offset]
        return Token(TokenType.EOF,"\0",None,0)

    def __previous(self)->Token:
        return self.__peek(-1)

    def __advance(self):
        self.__current+=1

    def __take(self):
        token=self.__peek()
        self.__advance()
        return token

    def __consume(self,mtype:TokenType):#mtype means match type
        token=self.__peek()
        if token.type==mtype:
            self.__advance()
            return
        raise ValueError(f"[line:{token.line}]{token.lexeme} should be {mtype} instead of {token.type}")

    def __match(self,mtype:TokenType)->bool:
        if self.__peek().type==mtype:
            self.__advance()
            return True
        return False

    def __number(self)->Expression:
        token=self.__take()
        if token.type!=TokenType.NUMBER:
            raise ValueError(
                f"[line:{token.line}]{token.lexeme} should be a number instead of {token.type}"
            )
        return NumberExpression(token)
    def __primary(self)->Expression:
        if self.__match(TokenType.LEFT_PARENT):
            expr=self.__term()
            self.__consume(TokenType.RIGHT_PARENT)
            return expr
        return self.__number()

    def __unary(self)->Expression:
        if self.__match(TokenType.MINUS):
            op=self.__previous()
            return UnaryExpression(op,self.__unary())
        return self.__primary()

    def __factor(self) -> Expression:
        expr=self.__unary()
        while self.__match(TokenType.STAR) or self.__match(TokenType.SLASH):
            op=self.__previous()
            right=self.__unary()
            expr= BinaryExpression(op,expr,right)
        return expr

    def __term(self)->Expression:
        expr=self.__factor()
        while self.__match(TokenType.PLUS) or self.__match(TokenType.MINUS):
            op=self.__previous()
            right=self.__factor()
            expr= BinaryExpression(op,expr,right)
        return expr

    def __expression_statement(self)->Statement:
        expr=self.__term()
        self.__consume(TokenType.SEMICOLON)
        return Statement(expr)

    #The main function
    def parser(self)->list[Statement]:
        statements=list()
        while not self.__is_at_end():
            statements.append(self.__expression_statement())
        return statements