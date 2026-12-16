"""Objętości brył."""
import math


def sphere_volume(r):
    return (4 / 3) * math.pi * r ** 3


def cuboid_volume(a, b, c):
    return a * b * c


def cylinder_volume(r, h):
    return math.pi * r ** 2 * h