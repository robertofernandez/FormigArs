# SPDX-License-Identifier: GPL-3.0-only
"""Compare synthetic gestures reproducibly using the same fits as the PoC."""

import argparse
from time import perf_counter

import numpy as np

from formigars.curves import FAMILIES, Points, errors, fit_curve


def fixtures() -> dict[str, Points]:
    t = np.linspace(0, 1, 128)
    rng = np.random.default_rng(42)
    arc = np.column_stack((100 * t, 40 * np.sin(np.pi * t)))
    return {
        "vertical": np.column_stack((np.zeros_like(t), 100 * t)),
        "arc": arc,
        "noisy": arc + rng.normal(0, 0.75, arc.shape),
        "cusp": np.column_stack((100 * t, 100 * np.abs(t - 0.5))),
        "loop": 40 * np.column_stack((np.sin(2 * np.pi * t), np.cos(2 * np.pi * t))),
        "duplicates": np.repeat(arc, 2, axis=0),
        "degenerate": np.zeros((16, 2)),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plot", action="store_true")
    options = parser.parse_args()
    print("fixture,family,controls,rms,max,fit_p50_ms,status")
    for name, points in fixtures().items():
        if options.plot:
            from matplotlib import pyplot as plt

            _, axes = plt.subplots()
            axes.set_title(name)
            axes.set_aspect("equal")
            axes.plot(*points.T, ".", label="samples")
        for family in FAMILIES:
            try:
                fit = fit_curve(points, family)
            except ValueError as error:
                print(f"{name},{family},,,,,{error}")
                continue
            durations = []
            for _ in range(20):
                start = perf_counter()
                fit_curve(points, family)
                durations.append(1000 * (perf_counter() - start))
            rms, maximum = errors(points, fit)
            print(
                f"{name},{family},{len(fit.controls)},{rms:.4f},{maximum:.4f},"
                f"{np.median(durations):.4f},ok"
            )
            if options.plot:
                axes.plot(*fit.evaluate(np.linspace(0, 1, 256)).T, label=family)
        if options.plot:
            axes.legend()
    if options.plot:
        plt.show()


if __name__ == "__main__":
    main()
