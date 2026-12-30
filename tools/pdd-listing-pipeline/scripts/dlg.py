"""Windows「打开」文件对话框：查找、枚举控件、填文件名（WM_SETTEXT 校验 / 剪贴板粘贴）。"""
import ctypes
import time
from ctypes import wintypes

u = ctypes.windll.user32

WM_SETTEXT = 0x000C
WM_GETTEXT = 0x000D
WM_GETTEXTLENGTH = 0x000E

EnumProc = ctypes.WINFUNCTYPE(ctypes.c_bool, wintypes.HWND, wintypes.LPARAM)


def find_dialog(class_name='#32770', title_kw='打开', timeout=8):
    """轮询查找标题含 title_kw 的顶层对话框（类名 #32770），返回 hwnd 或 None。"""
    end = time.time() + timeout
    while time.time() < end:
        found = []

        def cb(h, l):
            if u.IsWindowVisible(h):
                cls = ctypes.create_unicode_buffer(256)
                u.GetClassNameW(h, cls, 256)
                if cls.value == class_name:
                    n = u.GetWindowTextLengthW(h)
                    b = ctypes.create_unicode_buffer(n + 1)
                    u.GetWindowTextW(h, b, n + 1)
                    if title_kw in b.value:
                        found.append(h)
            return True

        u.EnumWindows(EnumProc(cb), 0)
        if found:
            return found[0]
        time.sleep(0.3)
    return None


def children(hwnd, cls=None):
    out = []

    def cb(h, l):
        c = ctypes.create_unicode_buffer(128)
        u.GetClassNameW(h, c, 128)
        if cls is None or c.value.lower() == cls.lower():
            out.append(h)
        return True

    u.EnumChildWindows(hwnd, EnumProc(cb), 0)
    return out


def get_text(h):
    n = u.SendMessageW(h, WM_GETTEXTLENGTH, 0, 0)
    b = ctypes.create_unicode_buffer(n + 2)
    u.SendMessageW(h, WM_GETTEXT, n + 2, b)
    return b.value


def set_text(h, text):
    b = ctypes.create_unicode_buffer(text)
    u.SendMessageW(h, WM_SETTEXT, 0, ctypes.cast(b, ctypes.c_void_p))


def foreground(h):
    u.keybd_event(0x12, 0, 0, 0); time.sleep(0.05); u.keybd_event(0x12, 0, 2, 0)
    u.SetForegroundWindow(h)
    time.sleep(0.5)


def filename_edit(dlg):
    edits = [h for h in children(dlg, 'edit') if u.IsWindowVisible(h)]
    return edits[-1] if edits else None
