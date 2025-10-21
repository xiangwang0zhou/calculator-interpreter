from Types import Statement, Expression, NumberExpression, UnaryExpression, TokenType, BinaryExpression


class Interpreter:
    def __init__(self,statements:list[Statement])->None:
        self.__statement=statements

    #work place
    def __eval(self,expr:Expression):
        match expr:
            case NumberExpression(value):
                if not value.literal:
                    raise ValueError(
                        f"{value}'s value not exist")
                return value.literal

            case UnaryExpression(op,value):
                if op.type != TokenType.MINUS:
                    raise ValueError(
                        f"{op} is not legal")
                result=self.__eval(value)
                return -result

            case BinaryExpression(op,left_expr,right_expr):
                left = self.__eval(left_expr)
                right= self.__eval(right_expr)
                match op.type:
                    case TokenType.PLUS:
                        return left+right
                    case TokenType.MINUS:
                        return left-right
                    case TokenType.STAR:
                        return left*right
                    case TokenType.SLASH:
                        return left/right
                    case _:
                        raise ValueError(
                            f"{op} is not a binary operation")
            case _:
                raise ValueError(f"{expr} is legal but not exist")

    def calculator(self)->list[float]:
        results=list()
        for statement in self.__statement:
            results.append(self.__eval(statement.expr))
        return results
