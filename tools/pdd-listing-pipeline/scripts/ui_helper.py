"""拼多多后台自动化：Win32 键鼠 / 剪贴板 / 滚轮 / 前台守卫 / 截图。

用法：把本文件所在目录加入 sys.path 后 `import ui_helper as ui`。
窗口句柄：自动查找标题含“拼多多”的 360/Chromium 浏览器窗口，找不到再找可见的浏览器窗口。
"""
import ctypes
import time
import sys

from PIL import ImageGrab

u = ctypes.windll.user32
k = ctypes.windll.kernel32
k.GlobalAlloc.restype = ctypes.c_void_p
k.GlobalLock.restype = ctypes.c_void_p
k.GlobalLock.argtypes = [ctypes.c_void_p]
k.GlobalUnlock.argtypes = [ctypes.c_void_p]
u.SetClipboardData.argtypes = [ctypes.c_uint, ctypes.c_void_p]

FG = None  # 浏览器窗口句柄，由 find_browser() 填充


def find_browser():
    """查找承载拼多多商家后台的浏览器窗口句柄（标题常为「商品列表 - 360安全浏览器 17.0」）。"""
    global FG
    import os
    env = os.environ.get('PDD_BROWSER_HWND')
    if env and u.IsWindow(int(env)):
        FG = int(env)
        return FG
    if FG and u.IsWindow(FG):
        return FG
    from ctypes import wintypes
    first, second = [], []

    def cb(h, l):
        if u.IsWindowVisible(h) and u.GetWindowTextLengthW(h):
            b = ctypes.create_unicode_buffer(u.GetWindowTextLengthW(h) + 1)
            u.GetWindowTextW(h, b, len(b))
            t = b.value
            if '360安全浏览器' in t or '360极速浏览器' in t:
                first.append(h)
            elif ('Chrome' in t or 'Edge' in t or '浏览器' in t) and ('拼多多' in t or '商家后台' in t):
                second.append(h)
        return True

    u.EnumWindows(ctypes.WINFUNCTYPE(ctypes.c_bool, wintypes.HWND, wintypes.LPARAM)(cb), 0)
    FG = (first or second or [None])[0]
    return FG


def ensure():
    """确保浏览器窗口最大化且处于前台（Alt 轻敲可解除前台锁）。"""
    h = find_browser()
    if not h:
        return False
    if u.IsZoomed(h) == 0:
        u.ShowWindow(h, 3)
        time.sleep(0.5)
    if u.GetForegroundWindow() != h:
        u.keybd_event(0x12, 0, 0, 0); time.sleep(0.03); u.keybd_event(0x12, 0, 2, 0)
        u.SetForegroundWindow(h)
        time.sleep(0.4)
    return True


def clipboard_set(text):
    buf = ctypes.create_unicode_buffer(text)
    size = ctypes.sizeof(buf)
    h = k.GlobalAlloc(0x0042, size)
    ptr = k.GlobalLock(h)
    ctypes.memmove(ptr, buf, size)
    k.GlobalUnlock(h)
    u.OpenClipboard(0)
    u.EmptyClipboard()
    u.SetClipboardData(13, h)
    u.CloseClipboard()
    time.sleep(0.15)


def click(x, y, dbl=False, right=False):
    ensure()
    u.SetCursorPos(int(x), int(y))
    time.sleep(0.08)
    if right:
        u.mouse_event(0x0008, 0, 0, 0, 0); u.mouse_event(0x0010, 0, 0, 0, 0)
    else:
        u.mouse_event(2, 0, 0, 0, 0); u.mouse_event(4, 0, 0, 0, 0)
    time.sleep(0.1)
    if dbl:
        u.mouse_event(2, 0, 0, 0, 0); u.mouse_event(4, 0, 0, 0, 0)
    time.sleep(0.15)


def click_raw(x, y, dbl=False):
    """不做 ensure() 的点击：用于文件对话框等会抢焦点的窗口。"""
    u.SetCursorPos(int(x), int(y))
    time.sleep(0.15)
    for _ in range(2 if dbl else 1):
        u.mouse_event(2, 0, 0, 0, 0); time.sleep(0.03); u.mouse_event(4, 0, 0, 0, 0)
        time.sleep(0.12)


def key(vk, times=1):
    ensure()
    for _ in range(times):
        u.keybd_event(vk, 0, 0, 0)
        time.sleep(0.03)
        u.keybd_event(vk, 0, 2, 0)
        time.sleep(0.05)


def hotkey(*vks):
    ensure()
    for vk in vks:
        u.keybd_event(vk, 0, 0, 0); time.sleep(0.03)
    for vk in reversed(vks):
        u.keybd_event(vk, 0, 2, 0); time.sleep(0.03)


def paste(text):
    clipboard_set(text)
    hotkey(0x11, 0x56)
    time.sleep(0.25)


def scroll(delta, x=960, y=500, times=1):
    """delta>0 向上滚，<0 向下滚，一个单位=一格滚轮。"""
    ensure()
    u.SetCursorPos(int(x), int(y))
    time.sleep(0.08)
    for _ in range(times):
        u.mouse_event(0x0800, 0, 0, ctypes.c_uint(delta * 120).value, 0)
        time.sleep(0.08)
    time.sleep(0.3)


def shot(path=None, box=None):
    im = ImageGrab.grab()
    if box:
        im = im.crop(box)
    if path:
        im.save(path)
    return im


def blue_center(img, box, thresh=((0, 180), (180, 255), (50, 80))):
    """在 box=(l,t,r,b) 内找蓝色实心按钮的像素中心，返回 (cx,cy,n)；找不到返回 None。
    默认阈值针对拼多多主按钮 rgb(≈64,124,255) / (≈51,103,255)。"""
    import numpy as np
    a = np.array(img.convert('RGB').crop(box)).astype(int)
    r, g, b = a[:, :, 0], a[:, :, 1], a[:, :, 2]
    mask = (b > 180) & (b - r > 80) & (b - g > 50)
    ys, xs = np.nonzero(mask)
    if len(xs) == 0:
        return None
    return (int(xs.mean()) + box[0], int(ys.mean()) + box[1], len(xs))


if __name__ == '__main__':
    h = find_browser()
    print('browser hwnd:', h)
