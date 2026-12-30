# SPDX-License-Identifier: GPL-3.0-only
"""Qt Widgets canvas with document coordinates and asynchronous fitting."""

import sys
from math import log

import numpy as np
from PySide6.QtCore import (
    QObject,
    QPoint,
    QPointF,
    QRect,
    QRectF,
    QRunnable,
    Qt,
    QThreadPool,
    QTimer,
    Signal,
    Slot,
)
from PySide6.QtGui import (
    QColor,
    QKeyEvent,
    QMouseEvent,
    QPainter,
    QPainterPath,
    QPen,
    QWheelEvent,
)
from PySide6.QtWidgets import (
    QApplication,
    QGraphicsPathItem,
    QGraphicsScene,
    QGraphicsView,
)

from formigars.curves import Point, fit_curve


class FitSignals(QObject):
    finished = Signal(int, object, str)


class FitTask(QRunnable):
    def __init__(self, generation: int, samples: tuple[Point, ...]) -> None:
        super().__init__()
        self.generation = generation
        self.samples = samples
        self.signals = FitSignals()

    @Slot()
    def run(self) -> None:
        try:
            fit = fit_curve(np.asarray(self.samples), "bezier")
            result = fit.evaluate(np.linspace(0, 1, 128)).tolist()
        except Exception as error:
            self.signals.finished.emit(self.generation, None, str(error))
        else:
            self.signals.finished.emit(self.generation, result, "")


class Canvas(QGraphicsView):
    fit_finished = Signal(bool)

    def __init__(self, document_rect: QRectF | None = None) -> None:
        super().__init__()
        self._document_rect = (
            QRectF(0, 0, 800, 600) if document_rect is None else QRectF(document_rect)
        )
        self.setScene(QGraphicsScene(self))
        # Leave room to pan around the page even at the minimum zoom.
        self.setSceneRect(self._document_rect.adjusted(-16384, -16384, 16384, 16384))
        self.setRenderHint(QPainter.RenderHint.Antialiasing)
        self.setTransformationAnchor(QGraphicsView.ViewportAnchor.NoAnchor)
        self.setResizeAnchor(QGraphicsView.ViewportAnchor.AnchorViewCenter)
        self.setMouseTracking(True)
        self.setWindowTitle(
            "FormigArs · arrastrá para dibujar · rueda para zoom · botón medio para desplazar"
        )
        self.resize(960, 640)
        self.centerOn(self._document_rect.center())
        self.pool = QThreadPool(self)
        self.pool.setMaxThreadCount(1)
        self.strokes: list[tuple[Point, ...]] = []
        self.generation = 0
        self.samples: list[Point] = []
        self.preview = QPainterPath()
        self.preview_item: QGraphicsPathItem | None = None
        self.pan_origin: QPoint | None = None

    def drawBackground(self, painter: QPainter, exposed: QRectF | QRect) -> None:
        painter.fillRect(exposed, QColor("#dfdcd5"))
        painter.fillRect(
            QRectF(exposed).intersected(self._document_rect), QColor("#fcfaf5")
        )

    def document_to_viewport(self, position: QPointF) -> QPointF:
        return self.viewportTransform().map(position)

    def viewport_to_document(self, position: QPointF) -> QPointF:
        inverse, _ = self.viewportTransform().inverted()
        return inverse.map(position)

    def mousePressEvent(self, event: QMouseEvent) -> None:
        if event.button() == Qt.MouseButton.MiddleButton and self.preview_item is None:
            self.pan_origin = event.position().toPoint()
            self.setCursor(Qt.CursorShape.ClosedHandCursor)
        elif event.button() == Qt.MouseButton.LeftButton and self.pan_origin is None:
            self.generation += 1
            self.pool.clear()
            point = self.viewport_to_document(event.position())
            self.samples = [(point.x(), point.y())]
            self.preview = QPainterPath(point)
            self.preview_item = self.scene().addPath(
                self.preview, QPen(QColor("#5d5650"), 2)
            )
        else:
            super().mousePressEvent(event)
            return
        event.accept()

    def _capture(self, event: QMouseEvent) -> None:
        if self.preview_item is not None:
            point = self.viewport_to_document(event.position())
            self.samples.append((point.x(), point.y()))
            self.preview.lineTo(point)
            self.preview_item.setPath(self.preview)

    def _pan_to(self, event: QMouseEvent) -> None:
        if self.pan_origin is not None:
            position = event.position().toPoint()
            delta = position - self.pan_origin
            self.pan_origin = position
            horizontal, vertical = self.horizontalScrollBar(), self.verticalScrollBar()
            horizontal.setValue(horizontal.value() - delta.x())
            vertical.setValue(vertical.value() - delta.y())

    def mouseMoveEvent(self, event: QMouseEvent) -> None:
        if self.pan_origin is not None:
            self._pan_to(event)
        elif self.preview_item is not None:
            self._capture(event)
        else:
            super().mouseMoveEvent(event)
            return
        event.accept()

    def mouseReleaseEvent(self, event: QMouseEvent) -> None:
        if (
            event.button() == Qt.MouseButton.MiddleButton
            and self.pan_origin is not None
        ):
            self._pan_to(event)
            self.pan_origin = None
            self.unsetCursor()
        elif (
            event.button() == Qt.MouseButton.LeftButton
            and self.preview_item is not None
        ):
            self._capture(event)
            self.preview_item = None
            self.submit(tuple(self.samples))
            self.samples = []
        else:
            super().mouseReleaseEvent(event)
            return
        event.accept()

    def wheelEvent(self, event: QWheelEvent) -> None:
        delta = (
            event.pixelDelta().y()
            if not event.pixelDelta().isNull()
            else event.angleDelta().y()
        )
        if not delta:
            event.ignore()
            return
        current = self.transform().m11()
        requested = log(current, 1.2) + delta / 120
        target = 1.2 ** min(log(8.0, 1.2), max(log(0.125, 1.2), requested))
        if abs(target - current) > 1e-12:
            anchor = self.viewport_to_document(event.position())
            self.scale(target / current, target / current)
            error = self.document_to_viewport(anchor) - event.position()
            horizontal, vertical = self.horizontalScrollBar(), self.verticalScrollBar()
            horizontal.setValue(round(horizontal.value() + error.x()))
            vertical.setValue(round(vertical.value() + error.y()))
        event.accept()

    def keyPressEvent(self, event: QKeyEvent) -> None:
        if event.key() == Qt.Key.Key_Escape:
            self.close()
        else:
            super().keyPressEvent(event)

    def submit(self, samples: tuple[Point, ...]) -> None:
        self.strokes.append(samples)
        task = FitTask(self.generation, samples)
        task.signals.finished.connect(
            self._show_fit, Qt.ConnectionType.QueuedConnection
        )
        self.pool.start(task)

    @Slot(int, object, str)
    def _show_fit(
        self, generation: int, points: list[Point] | None, error: str
    ) -> None:
        if generation != self.generation:
            return
        if points is None:
            self.setToolTip(error)
            self.fit_finished.emit(False)
            return
        path = QPainterPath()
        path.moveTo(*points[0])
        for point in points[1:]:
            path.lineTo(*point)
        self.scene().addPath(path, QPen(QColor("#007c78"), 2))
        self.setToolTip("")
        self.fit_finished.emit(True)


def main() -> int:
    app = QApplication(sys.argv[:1])
    canvas = Canvas()
    canvas.show()
    if "--smoke" in sys.argv[1:]:
        canvas.fit_finished.connect(lambda ok: app.exit(0 if ok else 1))
        QTimer.singleShot(5000, lambda: app.exit(1))
        QTimer.singleShot(
            0, lambda: canvas.submit(((280, 300), (400, 220), (520, 300)))
        )
    result = app.exec()
    canvas.pool.waitForDone()
    return result
