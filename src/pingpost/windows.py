"""Windows popups ("toasts"). Import this file only on Windows."""

from collections.abc import Callable
from pathlib import Path

from windows_toasts import (
    InteractableWindowsToaster,
    NotificationSetting,
    Toast,
    ToastButton,
    ToastNotificationMode,
    WindowsToaster,
)
from windows_toasts.register_hkey_aumid import register_hkey

from pingpost.models import Message


class WindowsPopup:
    """Buttons need an app_id, such as "MyName.MyApp", and on_click.

    The app is then registered with Windows for the current user, because that is how
    Windows knows where to send a click. on_click gets the button's value, on another thread.
    """

    def __init__(
        self,
        app_name: str,
        app_id: str | None = None,
        icon: Path | None = None,  # an .ico file, used only with an app_id
        on_click: Callable[[str], None] | None = None,
    ) -> None:
        self._has_buttons = bool(app_id and on_click)
        if not self._has_buttons:
            self._toaster = WindowsToaster(app_name)
            return
        register_hkey(app_id, app_name, icon, activator=True)
        self._toaster = InteractableWindowsToaster(app_name, app_id)
        # A click beside the buttons has no value, so there is nothing to pass on.
        self._toaster.on_activated = lambda click: click.arguments and on_click(click.arguments)

    def __call__(self, message: Message) -> None:
        if message.buttons and not self._has_buttons:
            raise ValueError("buttons need an app_id and on_click")

        # None means Windows has not seen this app name before, which is fine.
        setting = self._toaster.notification_setting
        if setting not in (None, NotificationSetting.Enabled):
            raise RuntimeError(f"Windows notifications are turned off: {setting.name}")

        lines = [message.title, message.body] if message.body else [message.title]
        # "background" means a click doesn't bring any window to the front.
        buttons = [ToastButton(b.label, b.value, background=True) for b in message.buttons]
        self._toaster.show_toast(Toast(lines, actions=buttons))

    def is_muted(self) -> bool:
        """True during Do Not Disturb, when popups may go straight to the notification centre."""
        return self._toaster.notification_mode != ToastNotificationMode.Unrestricted
