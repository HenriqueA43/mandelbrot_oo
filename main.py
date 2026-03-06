#! /usr/bin/env python3
from copy import copy
import math
import os
from statistics import mean
import sys, argparse
from types import NoneType
from typing import Callable




def map(val: float, smin: float, smax: float, dmin: float, dmax: float) -> float:
    return (val - smin)/(smax - smin)*(dmax-dmin) + dmin

# def squarez(z: Complex) -> Complex:
#     return (z[0]**2 - z[1]**2, 2*z[0]*z[1])

type lims  = tuple[(float, float)] 
type point = tuple[(float, float)] 
# type complex = tuple[(float, float)] 

class Complex:
    def __init__(self, r:float, i:float):
        self.r: float = r
        self.i: float = i

    def abs(self)  -> float:
        return float(math.sqrt(self.r**2 + self.i**2))

    def __add__(self, other: Complex) -> Complex:
        return Complex(self.r + other.r, self.i + other.i)

    def __pow__(self, pow: float) -> Complex:
        theta: float = (pow*math.atan(self.i/(self.r+1e-10)))#%(2*math.pi)
        r = self.abs()**pow
        return Complex(r*math.cos(theta),r*math.sin(theta))  # pyright: ignore[reportAny]

    def __str__(self) -> str:  # pyright: ignore[reportImplicitOverride]
        return f"{self.r} + {self.i}i"


# keywords
CLEAR_SCREEN    = "\033[2J"
SCREEN_START    = "\033[H"
LUMINANCE_MAP   = " .'`^,:;Il!i><~+_-?][}{1)(|/tfjrxnuvczXYUJCLQ0OZmwqpdbkhao*#MW&8%B@$"
MAXITER         = 500
POW             = 2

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

    @property
    def center(self) -> Complex:
        return self._center

    @center.setter
    def center(self, val: Complex) -> None:
        print("Cannot set the value of center directly.")


    def __init__(self, xlims: lims = None, ylims: lims = None) -> None:  # pyright: ignore[reportArgumentType]
        super().__init__()
        self._width, self._height = os.get_terminal_size()
        self.xlim = xlims
        self.ylim = ylims
        self._center: Complex = Complex(mean(self.xlim), mean(self.ylim))
        self._matrix: list[Complex] = self._get_point_matrix()
    
    def _get_point_matrix(self) -> list[Complex]:
        matrix: list[Complex] = []
        for y in range(self._height):
            y_p = map(y, 0, self._height, *self.ylim)
            line: list[Complex] = []
            for x in range(self._width):
                x_p = map(x, 0, self._width, *self.xlim)
                line.append(Complex(x_p, y_p))
            matrix.extend(line)
        return matrix

    def get_point_matrix(self) -> list[Complex]:
        return self._matrix


    def print(self, matrix: list[str]) -> None:
        print(''.join(matrix))

    
def calc_mandelbrot(point: Complex) -> str:
    global LUMINANCE_MAP
    global MAXITER
    global POW 

    z: Complex = copy(point)
    i = 0
    while i < MAXITER:
        if z.abs() > 2:
            break
        z = z**POW +  point
        i+=1
    return LUMINANCE_MAP[int(map(i, 0, MAXITER, 0, len(LUMINANCE_MAP)-1))]

def calc_frac_image(points: list[Complex], frac: Callable[[Complex],str]) -> list[str]:
    results: list[str] = []
    for z in points:
        results.append(frac(z))
    return results
    

def sanity(point: Complex) -> str:
    return '*' if point.abs() <= 1 else ' '
    


def main():
    global POW
    global MAXITER

    parser = argparse.ArgumentParser()
    _ = parser.add_argument("-x", action="store", nargs = 2, type=float, required=False, default=(-2, 1), help="x limits for screen")
    _ = parser.add_argument("-y", action="store", nargs = 2, type=float, required=False, default=(1.15,-1.15), help="y limits for screen")
    _ = parser.add_argument('-i', "--max_iter", action = "store", type=int, required=False, default = 500, help="maximum number of iterations")
    _ = parser.add_argument('-p', "--pow", action = "store", type=float, required=False, default = 2, help="power to mandelbrot equation")
    args = parser.parse_args()
    
    MAXITER = int(args.max_iter)  # pyright: ignore[reportAny, reportConstantRedefinition]
    POW = float(args.pow)  # pyright: ignore[reportAny, reportConstantRedefinition]
    screen = Screen(args.x, args.y)  # pyright: ignore[reportAny]
    screen.print(calc_frac_image(screen.get_point_matrix(), calc_mandelbrot))


    # print(screen.get_point_matrix())



if __name__ == "__main__":
    main()
