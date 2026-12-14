# Created By: Virgil Dupras
# Created On: 2009-04-23
# Copyright 2015 Hardcoded Software (http://www.hardcoded.net)
#
# This software is licensed under the "GPLv3" License as described in the "LICENSE" file,
# which should be included with this package. The terms are also available at
# http://www.gnu.org/licenses/gpl-3.0.html

from PyQt6.QtCore import Qt, pyqtSignal, QItemSelectionModel, QModelIndex
from PyQt6.QtGui import QBrush, QFont, QFontMetrics
from PyQt6.QtWidgets import QTableView

from dupeguru.hscommon.trans import trget

from dupeguru.qt.link_symbols import LinkSymbolDelegate
from dupeguru.qt.table import Table
from dupeguru.core.zip_scan import is_virtual_file

tr = trget("ui")

# The data role giving a row's core.links.LinkMark, for the delegate that draws it.
LINK_MARK_ROLE = Qt.ItemDataRole.UserRole + 1


def folder_count_tooltip(include_subfolders: bool) -> str:
    """The header tooltip of a folder count column, which says what its two numbers count."""
    if include_subfolders:
        return tr(
            "How many files of this folder are in this list / Total files in this folder (both include subfolders)"
        )
    return tr("How many files of this folder are in this list / Total files in this folder")


class ResultsModel(Table):
    def __init__(self, app, view, **kwargs):
        model = app.model.result_table
        super().__init__(model, view, **kwargs)
        # The header gets a selection model of its own, which stays empty. With the view's, each
        # repaint of the header after the selection changed asks, for every column, whether all
        # its rows are selected, which goes over every selected row: seconds with tens of
        # thousands of them. Sorting is what a click on the header does here, not selecting.
        self._headerSelectionModel = QItemSelectionModel(self)
        view.horizontalHeader().setSelectionModel(self._headerSelectionModel)
        view.horizontalHeader().setSortIndicator(1, Qt.SortOrder.AscendingOrder)
        font = view.font()
        font.setPointSize(app.prefs.tableFontSize)
        view.setFont(font)
        fm = QFontMetrics(font)
        view.verticalHeader().setDefaultSectionSize(fm.height() + 2)
        self.link_symbol_delegate = LinkSymbolDelegate(self, "marked", LINK_MARK_ROLE)
        view.setItemDelegate(self.link_symbol_delegate)

        app.willSavePrefs.connect(self.appWillSavePrefs)
        self.prefs = app.prefs

    def _getData(self, row, column, role):
        if column.name == "marked":
            if role == LINK_MARK_ROLE:
                return row.link_mark
            if role == Qt.ItemDataRole.ToolTipRole:
                mark = row.link_mark
                return mark.tooltip if mark is not None else None
            if role == Qt.ItemDataRole.BackgroundRole and row.isref:
                return QBrush(self.prefs.result_table_ref_background_color)
            if role == Qt.ItemDataRole.CheckStateRole and row.markable:
                return Qt.CheckState.Checked if row.marked else Qt.CheckState.Unchecked
            return None
        if role == Qt.ItemDataRole.DisplayRole:
            data = row.data_delta if self.model.delta_values else row.data
            return data[column.name]
        elif role == Qt.ItemDataRole.ForegroundRole:
            if row.isref:
                return QBrush(self.prefs.result_table_ref_foreground_color)
            elif row.is_cell_delta(column.name):
                return QBrush(self.prefs.result_table_delta_foreground_color)
        elif role == Qt.ItemDataRole.BackgroundRole:
            if row.isref:
                return QBrush(self.prefs.result_table_ref_background_color)
        elif role == Qt.ItemDataRole.FontRole:
            font = QFont(self.view.font())
            if self.prefs.reference_bold_font:
                font.setBold(row.isref)
            # A reference about to be acted on must not look like the ones being kept
            font.setStrikeOut(row.isref and row.marked)
            return font
        elif role == Qt.ItemDataRole.EditRole and column.name == "name":
            return row.data[column.name]
        return None

    def _getFlags(self, row, column):
        flags = Qt.ItemFlag.ItemIsEnabled | Qt.ItemFlag.ItemIsSelectable
        if column.name == "marked":
            if row.markable:
                flags |= Qt.ItemFlag.ItemIsUserCheckable
        elif column.name == "name" and not is_virtual_file(row._dupe):
            flags |= Qt.ItemFlag.ItemIsEditable
        return flags

    def _setData(self, row, column, value, role):
        if role == Qt.ItemDataRole.CheckStateRole:
            if column.name == "marked":
                row.marked = bool(value)
                return True
        elif role == Qt.ItemDataRole.EditRole and column.name == "name":
            return self.model.rename_selected(value)
        return False

    def sort(self, column, order):
        column = self.model.COLUMNS[column]
        self.model.sort(column.name, order == Qt.SortOrder.AscendingOrder)

    # --- Properties
    @property
    def power_marker(self):
        return self.model.power_marker

    @power_marker.setter
    def power_marker(self, value):
        self.model.power_marker = value

    @property
    def delta_values(self):
        return self.model.delta_values

    @delta_values.setter
    def delta_values(self, value):
        self.model.delta_values = value

    # --- Events
    def appWillSavePrefs(self):
        self.model._columns.save_columns()

    # --- model --> view
    def invalidate_markings(self):
        # redraw view
        # HACK. this is the only way I found to update the widget without reseting everything
        self.view.scroll(0, 1)
        self.view.scroll(0, -1)


class ResultsView(QTableView):
    # --- Override
    def keyPressEvent(self, event):
        if event.text() == " ":
            self.spacePressed.emit()
            return
        super().keyPressEvent(event)

    def mouseDoubleClickEvent(self, event):
        self.doubleClicked.emit(QModelIndex())
        # We don't call the superclass' method because the default behavior is to rename the cell.

    # --- Signals
    spacePressed = pyqtSignal()
