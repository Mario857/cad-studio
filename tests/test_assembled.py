"""The use pose of kits: what must fail, what only blocks "ready to print", and what is none of its business."""

from types import SimpleNamespace

from build123d import Align, Box, Pos

from cadstudio.assembled import assembled_check, missing_assembled
from cadstudio.report import Check, Report

BASE = Box(40, 40, 10, align=(Align.CENTER, Align.CENTER, Align.MIN))
PLATE = [BASE, Pos(60, 0, 0) * BASE]
STACK = [BASE, Pos(0, 0, 10.1) * BASE]
PROBE = dict(kind="solid", a=(0, 0, 1), b=(0, 0, 9), d=5, what="base")


def kit(assembled, probes=(PROBE,), **extra):
    return SimpleNamespace(assembled=assembled, assembled_probes=lambda *_: list(probes), **extra)


def test_real_use_pose_passes():
    assert assembled_check(kit(lambda: STACK), PLATE).status == "OK"


def test_print_plate_as_use_pose_fails():
    check = assembled_check(kit(lambda: list(PLATE)), PLATE)
    assert check.status == "FAIL" and "print layout again" in check.summary


def test_use_pose_without_probes_is_not_ready():
    check = assembled_check(kit(lambda: STACK, probes=()), PLATE)
    assert check.status == "WARN" and "assembled_probes" in check.summary
    report = Report("x", [check, Check("slice", "OK", "")])
    assert report.verdict == "PASS" and "no" in report.readiness()


def test_every_setting_is_checked():
    sunk = [Pos(0, 0, -5) * part for part in STACK]

    def assembled(setting=2):
        return sunk if setting == 3 else STACK

    assert assembled_check(kit(assembled), PLATE).status == "OK"  # neither SETTINGS nor ANGLES: only the default 2
    check = assembled_check(kit(assembled, SETTINGS=(1, 2, 3)), PLATE)
    assert check.status == "FAIL" and "setting 3" in check.summary


def test_kit_without_use_pose_warns_but_does_not_fail():
    check = missing_assembled(PLATE, {}, SimpleNamespace())
    assert check.status == "WARN" and "loose_set" in check.summary


def test_independent_parts_and_single_parts_are_left_alone():
    assert missing_assembled(PLATE, {"loose_set": True}, SimpleNamespace()).status == "SKIP"
    assert missing_assembled(PLATE, {"assembly": True}, SimpleNamespace()) is None
    assert missing_assembled([BASE], {}, SimpleNamespace()) is None
