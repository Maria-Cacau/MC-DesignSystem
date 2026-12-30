from PyQt6.QtWidgets import QProxyStyle, QStyle


class InsetBevelStyleMock(QProxyStyle):
    """Style whose push button bevel, the native click area, is inset like the macOS one."""

    INSET = 4

    def subElementRect(self, element, option, widget=None):
        rect = super().subElementRect(element, option, widget)
        if element is QStyle.SubElement.SE_PushButtonBevel:
            return rect.adjusted(self.INSET, self.INSET, -self.INSET, -self.INSET)
        return rect
