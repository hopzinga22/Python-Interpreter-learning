class NumberNode:
    def __init__(self, tok):
        self.tok = tok
        self.pos_start = self.tok.pos_start
        self.pos_end = self.tok.pos_end

    def __repr__(self):
        return f'{self.tok}'


class BinOpNode:
    def __init__(self, l_node, op_tok, r_node):
        self.l_node = l_node
        self.op_tok = op_tok
        self.r_node = r_node
        self.pos_start = self.l_node.pos_start
        self.pos_end = self.r_node.pos_end

    def __repr__(self):
        return f'({self.l_node}, {self.op_tok}, {self.r_node})'


class UnaryOpNode:
    def __init__(self, op_tok, node):
        self.op_tok = op_tok
        self.node = node
        self.pos_start = self.op_tok.pos_start
        self.pos_end = self.node.pos_end

    def __repr__(self):
        return f'({self.op_tok}, {self.node})'