"""Open the Re-Prioritize and Sort Duplicates Within Groups dialogs on the Folder category."""

from types import SimpleNamespace

import pytest
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QApplication

from dupeguru.core.engine import Group, Match
from dupeguru.core.tests.base import NamedObject, TestApp
from dupeguru.qt.preferences import Preferences
from dupeguru.qt.prioritize_dialog import PrioritizeDialog, SortDupesDialog


def make_group(*files):
    group = Group()
    for i, first in enumerate(files):
        for second in files[i + 1 :]:
            group.add_match(Match(first, second, 100))
    group.prioritize(list(files).index)
    return group


@pytest.fixture
def app():
    # Kept referenced until the test ends: a QApplication nothing refers to is deleted at once.
    application = QApplication.instance() or QApplication([])
    model = TestApp().app
    model.results.groups = [
        make_group(
            NamedObject("a", folder="/photos/2024"),
            NamedObject("b", folder="/photos/2025"),
            NamedObject("c", folder="/photos/2025/summer"),
        )
    ]
    model._results_changed()
    # Preferences() holds the defaults: nothing is read from or saved to the user's settings.
    yield SimpleNamespace(model=model, prefs=Preferences())
    del application


@pytest.mark.parametrize("dialog_class", [PrioritizeDialog, SortDupesDialog])
def test_folder_category_sizes_its_columns(app, dialog_class):
    # Sizing the columns of the Folder category's list used to call the header's protected
    # initStyleOption(), which PyQt refuses for a header the view created: RuntimeError.
    dialog = dialog_class(None, app)
    dialog.show()
    QApplication.processEvents()
    names = [dialog.categoryCombobox.itemText(i) for i in range(dialog.categoryCombobox.count())]
    dialog.categoryCombobox.setCurrentIndex(names.index("Folder"))
    QApplication.processEvents()
    assert dialog.criteriaTable.has_counts()
    assert dialog.criteriaTable.rowCount() == 3
    header = dialog.criteriaListView.header()
    label = dialog.criteriaTable.headerData(0, Qt.Orientation.Horizontal)
    assert header.sectionSize(0) >= header.fontMetrics().horizontalAdvance(label)
    dialog.close()
