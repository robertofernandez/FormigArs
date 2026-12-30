# SPDX-License-Identifier: GPL-3.0-only
import pytest
from PySide6.QtCore import QEvent, QPoint, QPointF, Qt
from PySide6.QtGui import QMouseEvent, QWheelEvent
from PySide6.QtTest import QTest
from PySide6.QtWidgets import QApplication
from pytestqt.qtbot import QtBot

from formigars.desktop import Canvas


def wheel(canvas: Canvas, position: QPointF, angle: int, pixels: int = 0) -> None:
    event = QWheelEvent(
        position,
        QPointF(canvas.viewport().mapToGlobal(position.toPoint())),
        QPoint(0, pixels),
        QPoint(0, angle),
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.NoModifier,
        Qt.ScrollPhase.NoScrollPhase,
        False,
    )
    QApplication.sendEvent(canvas.viewport(), event)


def test_drawing_submits_gesture_and_displays_fit(qtbot: QtBot) -> None:
    canvas = Canvas()
    qtbot.addWidget(canvas)
    canvas.show()
    viewport = canvas.viewport()
    with qtbot.waitSignal(canvas.fit_finished, timeout=5000) as complete:
        QTest.mousePress(viewport, Qt.MouseButton.LeftButton, pos=QPoint(100, 100))
        QTest.mouseMove(viewport, QPoint(150, 80))
        QTest.mouseRelease(viewport, Qt.MouseButton.LeftButton, pos=QPoint(180, 100))
    assert complete.args == [True]
    assert len(canvas.strokes) == 1
    assert len(canvas.strokes[0]) >= 2
    assert len(canvas.scene().items()) == 2


def test_stale_result_does_not_change_scene(qtbot: QtBot) -> None:
    canvas = Canvas()
    qtbot.addWidget(canvas)
    canvas.generation = 1
    canvas._show_fit(0, [(1.0, 1.0), (2.0, 2.0)], "")
    assert canvas.scene().items() == []


def test_pan_and_zoom_change_view_without_changing_strokes(qtbot: QtBot) -> None:
    canvas = Canvas()
    qtbot.addWidget(canvas)
    canvas.show()
    viewport = canvas.viewport()
    with qtbot.waitSignal(canvas.fit_finished, timeout=5000):
        QTest.mousePress(viewport, Qt.MouseButton.LeftButton, pos=QPoint(100, 100))
        QTest.mouseRelease(viewport, Qt.MouseButton.LeftButton, pos=QPoint(140, 120))
    original_strokes = tuple(canvas.strokes)
    original_bounds = canvas.scene().itemsBoundingRect()
    start = QPoint(150, 150)
    anchor = QPointF(152.25, 155.5)
    document_anchor = canvas.viewport_to_document(anchor)
    wheel(canvas, anchor, 120)
    assert canvas.transform().m11() == pytest.approx(1.2)
    error = canvas.document_to_viewport(document_anchor) - anchor
    assert abs(error.x()) <= 1
    assert abs(error.y()) <= 1

    before_pan = canvas.document_to_viewport(document_anchor)
    scroll = canvas.horizontalScrollBar().value()
    QTest.mousePress(viewport, Qt.MouseButton.MiddleButton, pos=start)
    QTest.mouseMove(viewport, start + QPoint(10, 5))
    QTest.mouseRelease(
        viewport, Qt.MouseButton.MiddleButton, pos=start + QPoint(25, 15)
    )
    assert canvas.horizontalScrollBar().value() == scroll - 25
    assert canvas.document_to_viewport(document_anchor) - before_pan == QPointF(25, 15)
    assert tuple(canvas.strokes) == original_strokes
    assert canvas.scene().itemsBoundingRect() == original_bounds


def test_zoom_limits_and_fractional_viewport_roundtrip(qtbot: QtBot) -> None:
    canvas = Canvas()
    qtbot.addWidget(canvas)
    canvas.show()
    anchor = QPointF(200.375, 240.125)
    wheel(canvas, anchor, angle=0, pixels=60)
    assert canvas.transform().m11() == pytest.approx(1.2**0.5)
    wheel(canvas, anchor, angle=120_000)
    assert canvas.transform().m11() == pytest.approx(8)
    wheel(canvas, anchor, angle=-120_000)
    assert canvas.transform().m11() == pytest.approx(0.125)
    mapped = canvas.document_to_viewport(canvas.viewport_to_document(anchor))
    assert (mapped.x(), mapped.y()) == pytest.approx((anchor.x(), anchor.y()))
    scroll = canvas.horizontalScrollBar()
    assert scroll.maximum() > scroll.minimum()


def test_drawing_captures_fractional_document_coordinates(qtbot: QtBot) -> None:
    canvas = Canvas()
    qtbot.addWidget(canvas)
    canvas.show()
    start = QPointF(130.25, 144.75)
    end = QPointF(185.625, 173.125)
    wheel(canvas, start, angle=120)
    expected = tuple(canvas.viewport_to_document(point) for point in (start, end))
    left = Qt.MouseButton.LeftButton
    with qtbot.waitSignal(canvas.fit_finished, timeout=5000):
        for kind, point, buttons in (
            (QEvent.Type.MouseButtonPress, start, left),
            (QEvent.Type.MouseButtonRelease, end, Qt.MouseButton.NoButton),
        ):
            event = QMouseEvent(
                kind, point, point, left, buttons, Qt.KeyboardModifier.NoModifier
            )
            QApplication.sendEvent(canvas.viewport(), event)
    assert len(canvas.strokes[0]) == 2
    for sample, point in zip(canvas.strokes[0], expected, strict=True):
        assert sample == pytest.approx((point.x(), point.y()))
