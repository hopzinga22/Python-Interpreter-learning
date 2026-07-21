from .errors import RTError


class Number:
    def __init__(self, value):
        self.value = value
        self.pos_start = None
        self.pos_end = None

    def set_pos(self, pos_start=None, pos_end=None):
        self.pos_start = pos_start
        self.pos_end = pos_end
        return self

    def added_by(self, other):
        if isinstance(other, Number):
            return Number(self.value + other.value), None
        return None, RTError(self.pos_start, other.pos_end, 'Expected a Number')

    def subt_by(self, other):
        if isinstance(other, Number):
            return Number(self.value - other.value), None
        return None, RTError(self.pos_start, other.pos_end, 'Expected a Number')

    def mult_by(self, other):
        if isinstance(other, Number):
            return Number(self.value * other.value), None
        return None, RTError(self.pos_start, other.pos_end, 'Expected a Number')

    def div_by(self, other):
        if isinstance(other, Number):
            if other.value == 0:
                return None, RTError(other.pos_start, other.pos_end, 'Division by zero')
            return Number(self.value / other.value), None
        return None, RTError(self.pos_start, other.pos_end, 'Expected a Number')

    def __repr__(self):
        return str(self.value)