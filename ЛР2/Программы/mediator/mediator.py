"""Mediator pattern applied to the CancerDetector viewer window.

The GUI of the thesis project has several widgets that must react to each other
(study list, slice viewer, candidate panel, detection runner). Without a mediator
each widget would hold references to all the others; with it every widget knows
only the mediator, and the coordination rules live in one place.
"""

from __future__ import annotations

from abc import ABC, abstractmethod


class Mediator(ABC):
    @abstractmethod
    def notify(self, sender: "Component", event: str, payload: object = None) -> None: ...


class Component:
    def __init__(self, mediator: Mediator | None = None) -> None:
        self.mediator = mediator
        self.log: list[str] = []

    def emit(self, event: str, payload: object = None) -> None:
        if self.mediator is not None:
            self.mediator.notify(self, event, payload)


class StudyList(Component):
    def select(self, series_uid: str) -> None:
        self.log.append(f"выбрано исследование {series_uid}")
        self.emit("study_selected", series_uid)


class SliceViewer(Component):
    def __init__(self, mediator: Mediator | None = None) -> None:
        super().__init__(mediator)
        self.series_uid: str | None = None
        self.slice_index = 0
        self.markers: list[tuple[float, float, float]] = []

    def open_study(self, series_uid: str) -> None:
        self.series_uid, self.slice_index, self.markers = series_uid, 0, []
        self.log.append(f"открыто исследование {series_uid}, срез 0")

    def show_slice(self, index: int) -> None:
        self.slice_index = index
        self.log.append(f"показан срез {index}")
        self.emit("slice_changed", index)

    def show_markers(self, candidates: list[tuple[float, float, float]]) -> None:
        self.markers = candidates
        self.log.append(f"отмечено кандидатов: {len(candidates)}")


class CandidatePanel(Component):
    def __init__(self, mediator: Mediator | None = None) -> None:
        super().__init__(mediator)
        self.items: list[tuple[float, float, float]] = []
        self.enabled = False

    def set_enabled(self, enabled: bool) -> None:
        self.enabled = enabled
        self.log.append("панель доступна" if enabled else "панель недоступна")

    def show(self, candidates: list[tuple[float, float, float]]) -> None:
        self.items = candidates
        self.log.append(f"карточек в панели: {len(candidates)}")

    def pick(self, row: int) -> None:
        self.log.append(f"выбрана карточка {row}")
        self.emit("candidate_picked", self.items[row])

    def request_detection(self) -> None:
        self.log.append("нажата кнопка «Найти кандидатов»")
        self.emit("detect_requested")


class DetectionRunner(Component):
    """Stand-in for the background worker: the detector itself is injected."""

    def __init__(self, detector, mediator: Mediator | None = None) -> None:
        super().__init__(mediator)
        self._detector = detector

    def run(self, series_uid: str) -> None:
        self.log.append(f"запуск поиска для {series_uid}")
        self.emit("detection_done", self._detector(series_uid))


class ViewerMediator(Mediator):
    """Coordinates the four widgets; the widgets never call each other."""

    def __init__(
        self,
        study_list: StudyList,
        viewer: SliceViewer,
        panel: CandidatePanel,
        runner: DetectionRunner,
    ) -> None:
        self.study_list, self.viewer, self.panel, self.runner = study_list, viewer, panel, runner
        for c in (study_list, viewer, panel, runner):
            c.mediator = self

    def notify(self, sender: Component, event: str, payload: object = None) -> None:
        if event == "study_selected":
            self.viewer.open_study(str(payload))
            self.panel.show([])
            self.panel.set_enabled(True)
        elif event == "detect_requested" and self.viewer.series_uid:
            self.runner.run(self.viewer.series_uid)
        elif event == "detection_done":
            candidates = list(payload)  # type: ignore[arg-type]
            self.panel.show(candidates)
            self.viewer.show_markers(candidates)
        elif event == "candidate_picked":
            _, _, z_slice = payload  # type: ignore[misc]
            self.viewer.show_slice(int(z_slice))
