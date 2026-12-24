"""These use a stand-in for Windows, so no popups appear while testing."""

import pytest

pytest.importorskip("windows_toasts", reason="needs Windows")

from windows_toasts import NotificationSetting, ToastActivatedEventArgs, ToastNotificationMode

from pingpost import Button, Message, windows


class FakeToaster:
    notification_setting = NotificationSetting.Enabled
    notification_mode = ToastNotificationMode.Unrestricted

    def __init__(self, app_name, app_id=None):
        self.app_name, self.app_id = app_name, app_id
        self.buttons = []
        self.shown = []

    def show_toast(self, toast):
        self.shown.append(list(toast.text_fields))
        self.buttons += [(b.content, b.arguments, b.background) for b in toast.actions]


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


DONE = Message(
    channel="windows", title="dbms lab", buttons=[Button(label="Done", value="done:42")]
)


def test_error_instead_of_dropping_buttons(popup):
    with pytest.raises(ValueError, match="buttons need an app_id"):
        popup(DONE)


def test_buttons_send_their_value_back(monkeypatch):
    registered, clicked = [], []
    monkeypatch.setattr(windows, "InteractableWindowsToaster", FakeToaster)
    monkeypatch.setattr(windows, "register_hkey", lambda *args, **more: registered.append(args))
    popup = windows.WindowsPopup("Dayloom", app_id="Dayloom.Test", on_click=clicked.append)

    popup(DONE)
    popup._toaster.on_activated(ToastActivatedEventArgs(arguments="done:42"))
    popup._toaster.on_activated(ToastActivatedEventArgs(arguments=""))  # beside the buttons

    assert registered == [("Dayloom.Test", "Dayloom", None)]
    assert popup._toaster.app_id == "Dayloom.Test"
    assert popup._toaster.buttons == [("Done", "done:42", True)]
    assert clicked == ["done:42"]


def test_reports_do_not_disturb(popup):
    assert popup.is_muted() is False

    popup._toaster.notification_mode = ToastNotificationMode.PriorityOnly

    assert popup.is_muted() is True
