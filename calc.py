import math


class Calculation:
    def __init__(self, gamma, beta, height, width, step_amount, overlap, thickness, percent):
        self.gamma = gamma
        self.beta = beta
        self.height = height
        self.base_width = width
        self.step_amount = step_amount
        self.overlap = overlap
        self.thickness = thickness
        self.percent = percent

        # Variables that must be calculated before starting the other calculations
        self.cutting_length = (self.thickness / math.sin(math.radians(self.beta))) * math.sin(math.radians(90))

    def calc_base_width(self):
        # The base width, messured on the longest side
        self.base_width = 2 * (((self.height / math.sin(math.radians(self.beta))) * math.sin((math.radians(self.gamma) / 2))) - self.step_amount * self.cutting_length)


    def calc_step_lengths(self):
        # The complete length of on side on the tree 
        self.site = (self.height / math.sin(math.radians(self.beta))) * math.sin(math.radians(90))

        if not self.percent:
            self.longer_top_step = (self.site / self.step_amount) + ((((self.overlap * (self.step_amount - 1)) - self.cutting_length) / self.step_amount) + self.cutting_length)
            self.other_steps = (self.site / self.step_amount) + (((self.overlap * (self.step_amount - 1)) - self.cutting_length) / self.step_amount)
        else:
            self.step = (self.site + (self.overlap * (self.step_amount - 1))) / ((self.step_amount - 1) * (1 - self.percent / 100) + 1)
            self.top_step_a = self.step
            self.top_step_b = self.step - self.cutting_length
            self.bottom_steps = self.step * (1 - self.percent / 100)