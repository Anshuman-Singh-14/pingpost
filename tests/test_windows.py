"""These use a stand-in for Windows, so no popups appear while testing."""

import pytest

pytest.importorskip("windows_toasts", reason="needs Windows")

from windows_toasts import NotificationSetting, ToastNotificationMode

from pingpost import Message, windows


class FakeToaster:
    notification_setting = NotificationSetting.Enabled
    notification_mode = ToastNotificationMode.Unrestricted

    def __init__(self, app_name):
        self.app_name = app_name
        self.shown = []

    def show_toast(self, toast):
        self.shown.append(list(toast.text_fields))


@pytest.fixture
def popup(monkeypatch):
    monkeypatch.setattr(windows, "WindowsToaster", FakeToaster)
    return windows.WindowsPopup("Dayloom")


def test_shows_title_and_body(popup):
    popup(Message(channel="windows", title="dbms lab", body="Starts at 4 pm"))

    assert popup._toaster.app_name == "Dayloom"
    assert popup._toaster.shown == [["dbms lab", "Starts at 4 pm"]]


def test_leaves_out_an_empty_body(popup):
    popup(Message(channel="windows", title="dbms lab"))

    assert popup._toaster.shown == [["dbms lab"]]


def test_first_use_of_an_app_name_is_allowed(popup):
    popup._toaster.notification_setting = None

    popup(Message(channel="windows", title="dbms lab"))

    assert len(popup._toaster.shown) == 1


def test_error_when_notifications_are_turned_off(popup):
    popup._toaster.notification_setting = NotificationSetting.DisabledForUser

    with pytest.raises(RuntimeError, match="turned off: DisabledForUser"):
        popup(Message(channel="windows", title="dbms lab"))
    assert popup._toaster.shown == []


def test_error_instead_of_dropping_buttons(popup):
    with pytest.raises(ValueError, match="buttons"):
        popup(Message(channel="windows", title="dbms lab", buttons=["Snooze"]))


def test_reports_do_not_disturb(popup):
    assert popup.is_muted() is False

    popup._toaster.notification_mode = ToastNotificationMode.PriorityOnly

    assert popup.is_muted() is True
