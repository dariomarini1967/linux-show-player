import unittest

from PyQt5.QtWidgets import QApplication

from lisp.core.has_properties import HasProperties
from lisp.core.properties import Property
from lisp.core.signal import Signal
from lisp.cues.cue_model import CueModel
from lisp.cues.media_cue import MediaCue
from lisp.plugins.list_layout.list_view import CueListView
from lisp.plugins.list_layout.models import CueListModel
from lisp.ui.icons import IconTheme


class FakeMedia(HasProperties):
    duration = Property(default=0)
    loop = Property(default=0)

    def __init__(self):
        super().__init__()
        self.elements_changed = Signal()
        self.error = Signal()
        self.eos = Signal()

    def element(self, name):
        return None


class ControlledMediaCue(MediaCue):
    controller = Property(default={})


class ListLayoutHotkeyTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])
        IconTheme.set_theme_name("lisp")

    def setUp(self):
        self.model = CueModel()
        self.list_model = CueListModel(self.model)
        self.view = CueListView(self.list_model)

    def tearDown(self):
        self.view.close()

    def add_cue(self, cue):
        self.model.add(cue)
        self.assertEqual(self.view.topLevelItemCount(), 1)
        item = self.view.topLevelItem(0)
        for column in range(self.view.columnCount()):
            self.assertIsNotNone(self.view.itemWidget(item, column))
        self.app.processEvents()
        return self.view.itemWidget(item, 7)

    def test_media_cue_without_controller_creates_all_columns(self):
        hotkey = self.add_cue(MediaCue(None, FakeMedia()))
        self.assertEqual(hotkey.text(), "")

    def test_controller_hotkey_is_displayed_and_updated(self):
        cue = ControlledMediaCue(None, FakeMedia())
        cue.controller = {"keyboard": [("Ctrl+A", "Default")]}
        hotkey = self.add_cue(cue)
        self.assertEqual(hotkey.text(), "Ctrl+A")

        cue.controller = {"keyboard": [("Ctrl+B", "Default")]}
        self.app.processEvents()
        self.assertEqual(hotkey.text(), "Ctrl+B")

        cue.controller = {}
        self.app.processEvents()
        self.assertEqual(hotkey.text(), "")


if __name__ == "__main__":
    unittest.main()
