# SPDX-License-Identifier: GPL-3.0-only
import numpy as np
import pytest

from formigars.curves import FAMILIES, Family, errors, fit_curve


@pytest.mark.parametrize("family", FAMILIES)
def test_fit_preserves_endpoints_and_samples(family: Family) -> None:
    points = np.array([[2.0, 0.0], [2.0, 5.0], [2.0, 5.0], [2.0, 10.0]])
    original = points.copy()
    fit = fit_curve(points, family)

    np.testing.assert_array_equal(fit.evaluate(np.array([0.0, 1.0])), points[[0, -1]])
    np.testing.assert_array_equal(points, original)
    assert errors(points, fit) == pytest.approx((0, 0))


@pytest.mark.parametrize("family", FAMILIES)
def test_fit_rejects_stationary_gesture(family: Family) -> None:
    with pytest.raises(ValueError, match="nonzero chord"):
        fit_curve(np.zeros((4, 2)), family)


def test_bezier_improves_curved_gesture() -> None:
    points = np.array([[0.0, 0.0], [1.0, 1.0], [2.0, 1.0], [3.0, 0.0]])
    assert (
        errors(points, fit_curve(points, "bezier"))[0]
        < errors(points, fit_curve(points, "line"))[0]
    )
