from krita import *
from .qt_compat import APP_DATA_LOCATION, QStandardPaths
import filecmp
import os
import shutil

class LayerVisibilitySwitchExtension(Extension):

    def __init__(self, parent):
        super().__init__(parent)
        self.plugin_dir = os.path.dirname(__file__)
        self.action_file_name = "layer_visibility_switch.action"

    def setup(self):
        self.install_action_file()

    def createActions(self, window):
        self.action_up = window.createAction("layer_vis_up", "Switch Visibility Up", "tools/scripts")
        self.action_up.triggered.connect(self.switch_up)

        self.action_down = window.createAction("layer_vis_down", "Switch Visibility Down", "tools/scripts")
        self.action_down.triggered.connect(self.switch_down)

    def install_action_file(self):
        try:
            data_location = QStandardPaths.writableLocation(APP_DATA_LOCATION)
            resources_dir = os.path.join(data_location, "krita")
            actions_dir = os.path.join(resources_dir, "actions")
            os.makedirs(actions_dir, exist_ok=True)

            src = os.path.join(self.plugin_dir, self.action_file_name)
            dst = os.path.join(actions_dir, self.action_file_name)

            if not os.path.exists(src):
                return
            if not os.path.exists(dst) or not filecmp.cmp(src, dst, shallow=False):
                shutil.copyfile(src, dst)
        except Exception:
            pass

    def switch_up(self):
        doc = Krita.instance().activeDocument()
        if not doc:
            return

        active = doc.activeNode()
        if not active:
            return

        parent = active.parentNode()
        if not parent:
            return

        children = parent.childNodes()
        try:
            idx = children.index(active)
            if idx + 1 < len(children):
                active.setVisible(False)
                active.setBlendingMode(active.blendingMode())

                next_node = children[idx + 1]
                doc.setActiveNode(next_node)
                next_node.setVisible(True)
                next_node.setBlendingMode(next_node.blendingMode())
        except ValueError:
            pass

    def switch_down(self):
        doc = Krita.instance().activeDocument()
        if not doc:
            return

        active = doc.activeNode()
        if not active:
            return

        parent = active.parentNode()
        if not parent:
            return

        children = parent.childNodes()
        try:
            idx = children.index(active)
            if idx > 0:
                active.setVisible(False)
                active.setBlendingMode(active.blendingMode())

                prev_node = children[idx - 1]
                doc.setActiveNode(prev_node)
                prev_node.setVisible(True)
                prev_node.setBlendingMode(prev_node.blendingMode())
        except ValueError:
            pass
