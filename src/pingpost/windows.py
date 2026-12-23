"""Windows popups ("toasts"). Import this file only on Windows."""

from windows_toasts import NotificationSetting, Toast, ToastNotificationMode, WindowsToaster

from pingpost.models import Message


class WindowsPopup:
    def __init__(self, app_name: str) -> None:
        self._toaster = WindowsToaster(app_name)

    def __call__(self, message: Message) -> None:
        if message.buttons:
            raise ValueError("Windows popups don't support buttons yet")

        # None means Windows has not seen this app name before, which is fine.
        setting = self._toaster.notification_setting
        if setting not in (None, NotificationSetting.Enabled):
            raise RuntimeError(f"Windows notifications are turned off: {setting.name}")

        lines = [message.title, message.body] if message.body else [message.title]
        self._toaster.show_toast(Toast(lines))

    def is_muted(self) -> bool:
        """True during Do Not Disturb, when popups may go straight to the notification centre."""
        return self._toaster.notification_mode != ToastNotificationMode.Unrestricted
