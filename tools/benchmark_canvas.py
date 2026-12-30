# SPDX-License-Identifier: GPL-3.0-only
"""Measure internal drawing and navigation costs on the Qt Widgets stress scene."""

import argparse
import platform
from collections.abc import Sequence
from time import perf_counter_ns

import numpy as np
from PySide6.QtCore import QEvent, QPoint, QPointF, QRectF, Qt
from PySide6.QtGui import (
    QColor,
    QImage,
    QMouseEvent,
    QPainterPath,
    QPen,
    QPixmap,
    QWheelEvent,
)
from PySide6.QtWidgets import QApplication

from formigars.curves import fit_curve
from formigars.desktop import Canvas


def populate(canvas: Canvas) -> None:
    image = QImage(4096, 4096, QImage.Format.Format_RGB32)
    image.fill(QColor("#efeee7"))
    reference = canvas.scene().addPixmap(QPixmap.fromImage(image))
    reference.setPos(-2048, -2048)
    for layer in range(20):
        x = -420 + 5 * layer
        y = -240 + 24 * layer
        path = QPainterPath(QPointF(x, y))
        for index in range(1, 501):
            path.lineTo(x + index * 1.5, y + 8 * np.sin(index / 12))
        canvas.scene().addPath(path, QPen(QColor("#ad9b81"), 1))


def report(label: str, durations: Sequence[float]) -> None:
    p50, p95, p99 = np.percentile(durations, [50, 95, 99])
    slow = sum(duration > 16.67 for duration in durations)
    print(
        f"{label}: p50={p50:.3f} ms p95={p95:.3f} ms p99={p99:.3f} ms >16.67 ms={slow}/{len(durations)}"
    )


def dispatch(
    canvas: Canvas,
    kind: QEvent.Type,
    x: float,
    y: float,
    held_button: Qt.MouseButton = Qt.MouseButton.LeftButton,
) -> None:
    point = QPointF(x, y)
    screen = QPointF(canvas.viewport().mapToGlobal(point.toPoint()))
    button = Qt.MouseButton.NoButton if kind == QEvent.Type.MouseMove else held_button
    buttons = (
        Qt.MouseButton.NoButton
        if kind == QEvent.Type.MouseButtonRelease
        else held_button
    )
    event = QMouseEvent(
        kind, point, screen, button, buttons, Qt.KeyboardModifier.NoModifier
    )
    QApplication.sendEvent(canvas.viewport(), event)


def measure_navigation(canvas: Canvas, count: int) -> None:
    viewport = canvas.viewport()
    middle = Qt.MouseButton.MiddleButton
    pan_times: list[float] = []
    zoom_times: list[float] = []
    dispatch(canvas, QEvent.Type.MouseButtonPress, 400, 300, middle)
    for step in range(count + 2):
        target_x = 420 if step % 2 == 0 else 400
        start = perf_counter_ns()
        dispatch(canvas, QEvent.Type.MouseMove, target_x, 300, middle)
        viewport.repaint()
        if step >= 2:
            pan_times.append((perf_counter_ns() - start) / 1e6)
    dispatch(canvas, QEvent.Type.MouseButtonRelease, target_x, 300, middle)
    anchor = QPointF(400, 300)
    screen = QPointF(viewport.mapToGlobal(anchor.toPoint()))
    for step in range(count + 2):
        event = QWheelEvent(
            anchor,
            screen,
            QPoint(),
            QPoint(0, 120 if step % 2 == 0 else -120),
            Qt.MouseButton.NoButton,
            Qt.KeyboardModifier.NoModifier,
            Qt.ScrollPhase.NoScrollPhase,
            False,
        )
        start = perf_counter_ns()
        QApplication.sendEvent(viewport, event)
        viewport.repaint()
        if step >= 2:
            zoom_times.append((perf_counter_ns() - start) / 1e6)
    report("Pan through synchronous viewport paint", pan_times)
    report("Zoom through synchronous viewport paint", zoom_times)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repetitions", type=int, default=10)
    args = parser.parse_args()
    if args.repetitions < 1:
        parser.error("--repetitions must be positive")
    app = QApplication([])
    canvas = Canvas(QRectF(-512, -384, 1024, 768))
    populate(canvas)
    canvas.show()
    app.processEvents()
    viewport = canvas.viewport()
    print(
        f"{platform.platform()} · Qt {app.platformName()} · "
        f"viewport {viewport.width()}×{viewport.height()} · DPR {viewport.devicePixelRatio():g}"
    )
    print("20 vector layers × 500 segments + one 4096×4096 reference, zoom 1×")
    gesture = np.column_stack(
        (np.arange(140, 540, 2), 320 + 40 * np.sin(np.arange(200) / 30))
    )
    event_durations: list[float] = []
    paint_durations: list[float] = []
    fit_durations: list[float] = []
    for repetition in range(args.repetitions + 1):
        dispatch(canvas, QEvent.Type.MouseButtonPress, *gesture[0])
        for x, y in gesture[1:]:
            start = perf_counter_ns()
            dispatch(canvas, QEvent.Type.MouseMove, x, y)
            ready = perf_counter_ns()
            viewport.repaint()
            end = perf_counter_ns()
            if repetition:
                event_durations.append((ready - start) / 1e6)
                paint_durations.append((end - start) / 1e6)
        preview_item = canvas.preview_item
        if preview_item is None:
            raise RuntimeError("Benchmark input did not start a stroke")
        canvas.scene().removeItem(preview_item)
        canvas.preview_item = None
        canvas.samples = []
    fit_curve(gesture, "bezier")
    for _ in range(args.repetitions * 10):
        start = perf_counter_ns()
        fit_curve(gesture, "bezier")
        fit_durations.append((perf_counter_ns() - start) / 1e6)
    report("Input dispatch and path update", event_durations)
    report("Input dispatch through synchronous viewport paint", paint_durations)
    report("Bézier fit in isolation", fit_durations)
    measure_navigation(canvas, args.repetitions * 10)


if __name__ == "__main__":
    main()
