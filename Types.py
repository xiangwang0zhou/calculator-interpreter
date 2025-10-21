from dataclasses import dataclass
from enum import Enum, auto
from typing import Union

class TokenType(Enum):
    NUMBER=auto()
    PLUS=auto()
    MINUS=auto()
    STAR=auto()
    SLASH=auto()
    LEFT_PARENT=auto()
    RIGHT_PARENT=auto()
    SEMICOLON=auto()
    EOF=auto()

@dataclass
class Token:
    type:TokenType
    lexeme:str
    literal:float|None
    line:int

class Expression:
    pass

@dataclass
class BinaryExpression(Expression):##for example: 1+2
    op:Token
    left:Expression
    right:Expression

@dataclass
class UnaryExpression(Expression):  ##for example: -22
    op: Token
    exp: Expression

@dataclass
class NumberExpression(Expression):
    value:Token

@dataclass
class Statement:
    expr:Expression

###
# like -231 +123
#                   Statement
#           /         |         \
# UnaryExpression      -        NumberExpression
#  /         |                       |
# -          231                    123