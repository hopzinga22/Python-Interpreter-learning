from .tokens import TT_PLUS, TT_MINUS, TT_MUL, TT_DIV
from .values import Number
from .rt_result import RTResult


class Interpreter:
    def visit(self, node):
        method_name = f'visit_{type(node).__name__}'
        method = getattr(self, method_name, self.no_visit_method)
        return method(node)

    def no_visit_method(self, node):
        raise Exception(f'No visit_{type(node).__name__} method defined')

    def visit_NumberNode(self, node):
        return RTResult().success(
            Number(node.tok.value).set_pos(node.pos_start, node.pos_end)
        )

    def visit_BinOpNode(self, node):
        res = RTResult()

        left = res.register(self.visit(node.l_node))
        if res.error: return res

        right = res.register(self.visit(node.r_node))
        if res.error: return res

        if node.op_tok.type == TT_PLUS:
            result, error = left.added_by(right)
        elif node.op_tok.type == TT_MINUS:
            result, error = left.subt_by(right)
        elif node.op_tok.type == TT_MUL:
            result, error = left.mult_by(right)
        elif node.op_tok.type == TT_DIV:
            result, error = left.div_by(right)

        if error:
            return res.failure(error)
        return res.success(result.set_pos(node.pos_start, node.pos_end))

    def visit_UnaryOpNode(self, node):
        res = RTResult()
        number = res.register(self.visit(node.node))
        if res.error: return res

        error = None
        if node.op_tok.type == TT_MINUS:
            number, error = number.mult_by(Number(-1))

        if error:
            return res.failure(error)
        return res.success(number.set_pos(node.pos_start, node.pos_end))