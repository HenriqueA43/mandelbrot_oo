from ast import Store
import os
import sys, argparse

def map(val: float, smin: float, smax: float, dmin: float, dmax: float) -> float:
    return (val - smin)/(smax - smin)*(dmax-dmin) + dmin

type lims = tuple[(float, float)] 

# keywords
CLEAR_SCREEN = "\033[2J"
SCREEN_START = "\033[H"

class Screen(object):
    _width: int = 100
    _height: int = 100

    _xlim: lims = (-1,1)
    _ylim: lims = (1,-1)

    @property
    def xlim(self):
        return self._xlim

    @xlim.setter
    def xlim(self, val: lims):
        if not val:
            return
        if val[0] == val[1]:
            raise ValueError("limits cannot be the same.")
        self._xlim = val

    @property
    def ylim(self):
        return self._ylim

    @ylim.setter
    def ylim(self, val: lims):
        if not val:
            return
        if val[0] == val[1]:
            raise ValueError("ylim must be positive.")
        self._ylim = val

    def __init__(self, xlims: lims = None, ylims: lims = None) -> None:  # pyright: ignore[reportArgumentType]
        super().__init__()
        self._width, self._height = os.get_terminal_size()
        self.xlim = xlims
        self.ylim = ylims

    def plotval(self, posx: float, posy: float, c: str  = "*"):
        x = int(map(posx, *self.xlim, 1, self._width+1))
        y = int(map(posy, *self.ylim, 1, self._height+1))
        print(f"{SCREEN_START}\033[{y};{x}H{c}{SCREEN_START}", end="")

    def update_screen(self)  -> None:
        self._width, self._height = os.get_terminal_size()



def main():
    parser = argparse.ArgumentParser()
    _ = parser.add_argument("-x", action="store", nargs = 2, type=float, required=False, default=(-2, 1), help="x limits for screen")
    _ = parser.add_argument("-y", action="store", nargs = 2, type=float, required=False, default=(1.15,-1.15), help="y limits for screen")
    args = parser.parse_args()
    
    screen = Screen(args.x, args.y)  # pyright: ignore[reportAny]
    




if __name__ == "__main__":
    main()
