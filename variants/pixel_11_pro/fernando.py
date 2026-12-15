"""Pixel 11 Pro slim shell with "Fernando" running up the back."""

from casekit.designs import slim_shell
from casekit.features import VerticalText
from phones.pixel_11_pro.spec import PHONE

TITLE = "Pixel 11 Pro case: Fernando"


def make():
    return slim_shell.make(PHONE, slim_shell.Options(text=VerticalText("Fernando")))
