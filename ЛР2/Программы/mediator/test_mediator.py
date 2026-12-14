"""Проверяю, как посредник передаёт события между компонентами просмотра КТ."""

from mediator import CandidatePanel, DetectionRunner, SliceViewer, StudyList, ViewerMediator


def build(detector=lambda uid: [(1.0, 2.0, 7.0)]):
    parts = StudyList(), SliceViewer(), CandidatePanel(), DetectionRunner(detector)
    ViewerMediator(*parts)
    return parts


def test_selecting_a_study_opens_it_in_the_viewer_and_enables_the_panel():
    study_list, viewer, panel, _ = build()
    study_list.select("uid-1")
    assert viewer.series_uid == "uid-1" and panel.enabled


def test_detection_result_reaches_both_panel_and_viewer():
    study_list, viewer, panel, _ = build()
    study_list.select("uid-1")
    panel.request_detection()
    assert panel.items == viewer.markers == [(1.0, 2.0, 7.0)]


def test_picking_a_candidate_moves_the_viewer_to_its_slice():
    study_list, viewer, panel, _ = build()
    study_list.select("uid-1")
    panel.request_detection()
    panel.pick(0)
    assert viewer.slice_index == 7


def test_detection_without_a_selected_study_does_nothing():
    _, viewer, panel, runner = build()
    panel.request_detection()
    assert runner.log == [] and viewer.markers == []
