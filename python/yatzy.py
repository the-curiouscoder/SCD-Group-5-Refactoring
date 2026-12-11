class Yatzy:

    @staticmethod
    def _counts(dice):
        counts = [0] * 6
        for die in dice:
            counts[die - 1] += 1
        return counts

    @staticmethod
    def chance(d1, d2, d3, d4, d5):
        return sum((d1, d2, d3, d4, d5))

    @staticmethod
    def yatzy(dice):
        return 50 if 5 in Yatzy._counts(dice) else 0

    @staticmethod
    def ones(d1, d2, d3, d4, d5):
        return Yatzy._upper_section_score((d1, d2, d3, d4, d5), 1)

    @staticmethod
    def twos(d1, d2, d3, d4, d5):
        return Yatzy._upper_section_score((d1, d2, d3, d4, d5), 2)

    @staticmethod
    def threes(d1, d2, d3, d4, d5):
        return Yatzy._upper_section_score((d1, d2, d3, d4, d5), 3)

    @staticmethod
    def _upper_section_score(dice, face):
        return sum(die for die in dice if die == face)

    def __init__(self, d1, d2, d3, d4, d5):
        self.dice = [d1, d2, d3, d4, d5]

    def fours(self):
        return self._upper_section_score(self.dice, 4)

    def fives(self):
        return self._upper_section_score(self.dice, 5)

    def sixes(self):
        return self._upper_section_score(self.dice, 6)

    @staticmethod
    def score_pair(d1, d2, d3, d4, d5):
        counts = Yatzy._counts((d1, d2, d3, d4, d5))

        highest_pair = max(
            (face for face, count in enumerate(counts, start=1) if count == 2),
            default=0
        )

        return highest_pair * 2

    @staticmethod
    def two_pair(d1, d2, d3, d4, d5):
        counts = Yatzy._counts((d1, d2, d3, d4, d5))
        pairs = [face for face in range(6, 0, -1) if counts[face - 1] >= 2]
        return sum(pairs) * 2 if len(pairs) == 2 else 0

    @staticmethod
    def four_of_a_kind(d1, d2, d3, d4, d5):
        counts = Yatzy._counts((d1, d2, d3, d4, d5))
        for face, count in enumerate(counts, start=1):
            if count >= 4:
                return face * 4
        return 0

    @staticmethod
    def three_of_a_kind(d1, d2, d3, d4, d5):
        counts = Yatzy._counts((d1, d2, d3, d4, d5))
        for face, count in enumerate(counts, start=1):
            if count >= 3:
                return face * 3
        return 0

    @staticmethod
    def smallStraight(d1, d2, d3, d4, d5):
        counts = Yatzy._counts((d1, d2, d3, d4, d5))
        return 15 if all(counts[face - 1] == 1 for face in range(1, 6)) else 0

    @staticmethod
    def largeStraight(d1, d2, d3, d4, d5):
        counts = Yatzy._counts((d1, d2, d3, d4, d5))
        return 20 if all(counts[face - 1] == 1 for face in range(2, 7)) else 0

    
    @staticmethod
    def _find_pair(counts):
        return next(
            (face for face, count in enumerate(counts, start=1) if count == 2),
            None
        )

    @staticmethod
    def _find_three_of_a_kind(counts):
        return next(
            (face for face, count in enumerate(counts, start=1) if count == 3),
            None
        )

    @staticmethod
    def fullHouse(d1, d2, d3, d4, d5):
        counts = Yatzy._counts((d1, d2, d3, d4, d5))

        pair = Yatzy._find_pair(counts)
        triple = Yatzy._find_three_of_a_kind(counts)

        if pair is None or triple is None:
            return 0

        return pair * 2 + triple * 3
