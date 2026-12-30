# SPDX-License-Identifier: GPL-3.0-only
"""Experimental parametric fits with endpoints fixed to the captured gesture."""

from dataclasses import dataclass
from typing import Literal

import numpy as np
from numpy.typing import NDArray
from scipy.interpolate import CubicSpline

type Family = Literal["line", "bezier", "spline"]
type Point = tuple[float, float]
type Points = NDArray[np.float64]

FAMILIES: tuple[Family, ...] = ("line", "bezier", "spline")


@dataclass(frozen=True)
class Fit:
    family: Family
    controls: tuple[Point, ...]
    knots: tuple[float, ...] = ()

    def evaluate(self, parameters: Points) -> Points:
        controls = np.asarray(self.controls)
        t = parameters[:, None]
        if self.family == "line":
            return np.asarray(
                (1 - t) * controls[0] + t * controls[-1], dtype=np.float64
            )
        if self.family == "bezier":
            u = 1 - t
            return np.asarray(
                u**3 * controls[0]
                + 3 * u**2 * t * controls[1]
                + 3 * u * t**2 * controls[2]
                + t**3 * controls[3],
                dtype=np.float64,
            )
        values: Points = CubicSpline(self.knots, controls, bc_type="natural")(
            parameters
        )
        values[parameters == 0] = controls[0]
        values[parameters == 1] = controls[-1]
        return values


def _point_tuple(points: Points) -> tuple[Point, ...]:
    return tuple((float(x), float(y)) for x, y in points)


def chord_parameters(points: Points) -> Points:
    if points.ndim != 2 or points.shape[1] != 2 or len(points) < 2:
        raise ValueError("At least two 2D samples are required")
    if not np.isfinite(points).all():
        raise ValueError("Samples must be finite")
    steps = np.diff(points, axis=0)
    lengths = np.hypot(steps[:, 0], steps[:, 1])
    distances = np.concatenate(([0.0], np.cumsum(lengths)))
    if not np.isfinite(distances[-1]) or distances[-1] == 0:
        raise ValueError("Gesture must have a finite, nonzero chord length")
    return np.asarray(distances / distances[-1], dtype=np.float64)


def fit_curve(points: Points, family: Family) -> Fit:
    parameters = chord_parameters(points)
    start, end = points[0], points[-1]
    if family == "line":
        return Fit(family, _point_tuple(points[[0, -1]]))
    if family == "bezier":
        t = parameters[:, None]
        u = 1 - t
        # Solve for offsets from the straight segment, including rank-deficient gestures.
        line = u * start + t * end
        basis = np.hstack((3 * u**2 * t, 3 * u * t**2))
        deltas = np.linalg.lstsq(basis, points - line, rcond=None)[0]
        controls = np.vstack(
            (
                start,
                start + (end - start) / 3 + deltas[0],
                end - (end - start) / 3 + deltas[1],
                end,
            )
        )
        return Fit(family, _point_tuple(controls))
    _, unique = np.unique(parameters, return_index=True)
    unique[-1] = len(points) - 1
    targets = np.linspace(0, 1, min(8, len(unique)))
    selected = unique[np.unique(np.searchsorted(parameters[unique], targets))]
    return Fit(
        family, _point_tuple(points[selected]), tuple(map(float, parameters[selected]))
    )


def errors(points: Points, fit: Fit) -> tuple[float, float]:
    residuals = points - fit.evaluate(chord_parameters(points))
    distances = np.hypot(residuals[:, 0], residuals[:, 1])
    return float(np.sqrt(np.mean(distances**2))), float(np.max(distances))
