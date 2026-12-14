"""Console run of the mediator example; prints what each widget did."""

from __future__ import annotations

from mediator import CandidatePanel, DetectionRunner, SliceViewer, StudyList, ViewerMediator


def fake_detector(series_uid: str) -> list[tuple[float, float, float]]:
    # Fixed output: the demo shows the interaction, not the detector quality.
    return [(10.0, 20.0, 45.0), (-5.0, 12.5, 80.0)]


def main() -> None:
    widgets = StudyList(), SliceViewer(), CandidatePanel(), DetectionRunner(fake_detector)
    study_list, viewer, panel, runner = widgets
    ViewerMediator(study_list, viewer, panel, runner)

    study_list.select("1.3.6.1.4.1.14519.5.2.1.6279.6001.100225287222365663678666836860")
    panel.request_detection()
    panel.pick(1)
    for name, w in zip(
        ("Список исследований", "Просмотрщик", "Панель кандидатов", "Запуск поиска"), widgets
    ):
        print(f"[{name}]")
        for line in w.log:
            print("   ", line)


if __name__ == "__main__":
    main()
