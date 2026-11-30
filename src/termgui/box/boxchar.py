from enum import Enum

# "Block Elements"
class BoxChar(Enum): # Box Char Children
    UPPER_HALF_BLOCK = '\u2580'
    LOWER_ONE_EIGHT_BLOCK = '\u2581'
    LOWER_ONE_QUARTER_BLOCK = '\u2582'
    LOWER_THREE_EIGHTHS_BLOCK = '\u2583'
    LOWER_HALF_BLOCK = '\u2584'
    LOWER_FIVE_EIGHTHS_BLOCK = '\u2585'
    LOWER_THREE_QUARTERS_BLOCK = '\u2586'
    LOWER_SEVEN_EIGHTS_BLOCK = '\u2587'
    FULL_BLOCK = '\u2588'
    LEFT_SEVEN_EIGHTHS_BLOCK = '\u2589'
    LEFT_THREE_QUARTERS_BLOCK = '\u258a'
    LEFT_FIVE_EIGHTHS_BLOCK = '\u258b'
    LEFT_HALF_BLOCK = '\u258c'
    LEFT_THREE_EIGHTHS_BLOCK = '\u258d'
    LEFT_ONE_QUARTER_BLOCK = '\u258e'
    LEFT_ONE_EIGHTH_BLOCK = '\u258f'
    RIGHT_HALF_BLOCK = '\u2590'
    LIGHT_SHADE = '\u2591'
    MEDIUM_SHADE = '\u2592'
    DARK_SHADE = '\u2593'
    UPPER_ONE_EIGHTH_BLOCK = '\u2594'
    RIGHT_ONE_EIGHTH_BLOCK = '\u2595'
    QUADRANT_LOWER_LEFT = '\u2596'
    QUADRANT_LOWER_RIGHT = '\u2597'
    QUADRANT_UPPER_LEFT = '\u2598'
    QUADRANT_UPPER_LEFT_AND_LOWER_LEFT_AND_LOWER_RIGHT = '\u2599'
    QUADRANT_UPPER_LEFT_AND_LOWER_RIGHT = '\u259a'
    QUADRANT_UPPER_LEFT_AND_UPPER_RIGHT_AND_LOWER_LEFT = '\u259b'
    QUADRANT_UPPER_LEFT_AND_UPPER_RIGHT_AND_LOWER_RIGHT = '\u259c'
    QUADRANT_UPPER_RIGHT = '\u259d'
    QUANDRANT_UPPER_RIGHT_AND_LOWER_LEFT = '\u259e'
    QUADRANT_UPPER_RIGHT_AND_LOWER_LEFT_AND_LOWER_RIGHT = '\u259f'

    EMPTY = '  '

    @classmethod
    def frommatrix(cls,matr:list[list[int|str|bool]]):
        #simplify
        m = []
        for line in matr:
            l = []
            for c in line:
                l.append(int(c))
            m.append(l)
        
        match m:
            case [
                [0,0],
                [0,0]
            ]:
                return 
            case [
                []
            ]:
            case _:
                pass