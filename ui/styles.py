"""
Professional Modern UI Theme - styles.py
Clean, professional light blue theme with proper spacing and modern design.
"""

PRIMARY_COLOR = "#0078D4"
PRIMARY_HOVER = "#106EBE"
PRIMARY_ACTIVE = "#0D5FA8"
SECONDARY_COLOR = "#50E3C2"
SUCCESS_COLOR = "#27AE60"
WARNING_COLOR = "#F39C12"
DANGER_COLOR = "#E74C3C"
BG_COLOR = "#F8F9FA"
SURFACE_COLOR = "#FFFFFF"
TEXT_PRIMARY = "#1A1A1A"
TEXT_SECONDARY = "#6C757D"
BORDER_COLOR = "#E1E4E8"
SHADOW_COLOR = "rgba(0, 120, 212, 0.1)"

LIGHT_THEME = """
    /* Global Styling */
    QMainWindow, QDialog, QWidget {
        background-color: #F8F9FA;
        color: #1A1A1A;
        font-family: 'Segoe UI', Arial, sans-serif;
        font-size: 13px;
    }

    QMainWindow {
        border: 1px solid #E1E4E8;
    }

    /* Labels */
    QLabel {
        color: #1A1A1A;
        background-color: transparent;
    }

    QLabel#TitleLabel {
        font-size: 28px;
        font-weight: bold;
        color: #0078D4;
        margin: 0px;
        padding: 10px 0px 5px 0px;
    }

    QLabel#SubtitleLabel {
        font-size: 15px;
        color: #6C757D;
        margin: 0px;
        padding: 5px 0px 15px 0px;
    }

    QLabel#StepLabel {
        font-size: 13px;
        font-weight: bold;
        color: #0078D4;
        padding: 8px 12px;
        background-color: #E8F4FF;
        border-radius: 4px;
    }

    /* Buttons - Primary */
    QPushButton {
        background-color: #F0F0F0;
        color: #1A1A1A;
        border: 1px solid #E1E4E8;
        border-radius: 6px;
        padding: 10px 20px;
        font-size: 13px;
        font-weight: 600;
        min-height: 24px;
        min-width: 80px;
    }

    QPushButton:hover {
        background-color: #E8E8E8;
        border: 1px solid #D1D5DB;
    }

    QPushButton:pressed {
        background-color: #D8D8D8;
    }

    QPushButton#PrimaryButton {
        background-color: #0078D4;
        color: #FFFFFF;
        border: none;
        font-weight: 700;
    }

    QPushButton#PrimaryButton:hover {
        background-color: #106EBE;
    }

    QPushButton#PrimaryButton:pressed {
        background-color: #0D5FA8;
    }

    QPushButton#SecondaryButton {
        background-color: #50E3C2;
        color: #FFFFFF;
        border: none;
        font-weight: 700;
    }

    QPushButton#SecondaryButton:hover {
        background-color: #3AC9A8;
    }

    QPushButton#SuccessButton {
        background-color: #27AE60;
        color: #FFFFFF;
        border: none;
    }

    QPushButton#SuccessButton:hover {
        background-color: #1E8449;
    }

    QPushButton#DangerButton {
        background-color: #E74C3C;
        color: #FFFFFF;
        border: none;
    }

    QPushButton#DangerButton:hover {
        background-color: #C0392B;
    }

    /* Input Fields */
    QLineEdit, QTextEdit, QPlainTextEdit {
        background-color: #FFFFFF;
        color: #1A1A1A;
        border: 1px solid #E1E4E8;
        border-radius: 6px;
        padding: 8px 12px;
        font-size: 13px;
        selection-background-color: #0078D4;
        selection-color: #FFFFFF;
        min-height: 20px;
    }

    QLineEdit:focus, QTextEdit:focus, QPlainTextEdit:focus {
        border: 2px solid #0078D4;
        padding: 7px 11px;
    }

    /* Combo Box */
    QComboBox {
        background-color: #FFFFFF;
        color: #1A1A1A;
        border: 1px solid #E1E4E8;
        border-radius: 6px;
        padding: 8px 12px;
        font-size: 13px;
        min-height: 20px;
    }

    QComboBox:focus {
        border: 2px solid #0078D4;
        padding: 7px 11px;
    }

    QComboBox::drop-down {
        subcontrol-origin: padding;
        subcontrol-position: top right;
        width: 25px;
        border-left: 1px solid #E1E4E8;
    }

    QComboBox::down-arrow {
        image: none;
        background-color: transparent;
    }

    /* Spin Box & Time Edit */
    QSpinBox, QDoubleSpinBox, QTimeEdit, QDateEdit {
        background-color: #FFFFFF;
        color: #1A1A1A;
        border: 1px solid #E1E4E8;
        border-radius: 6px;
        padding: 8px 12px;
        font-size: 13px;
        min-height: 20px;
    }

    QSpinBox:focus, QDoubleSpinBox:focus, QTimeEdit:focus, QDateEdit:focus {
        border: 2px solid #0078D4;
        padding: 7px 11px;
    }

    QSpinBox::up-button, QSpinBox::down-button,
    QDoubleSpinBox::up-button, QDoubleSpinBox::down-button,
    QTimeEdit::up-button, QTimeEdit::down-button,
    QDateEdit::up-button, QDateEdit::down-button {
        width: 24px;
        border-left: 1px solid #E1E4E8;
        background-color: #F8F9FA;
    }

    QSpinBox::up-button:hover, QSpinBox::down-button:hover,
    QDoubleSpinBox::up-button:hover, QDoubleSpinBox::down-button:hover,
    QTimeEdit::up-button:hover, QTimeEdit::down-button:hover,
    QDateEdit::up-button:hover, QDateEdit::down-button:hover {
        background-color: #0078D4;
    }

    /* Tables */
    QTableWidget {
        background-color: #FFFFFF;
        gridline-color: #E1E4E8;
        border: 1px solid #E1E4E8;
        border-radius: 6px;
        font-size: 13px;
    }

    QTableWidget::item {
        padding: 8px;
        border-right: 1px solid #E1E4E8;
        border-bottom: 1px solid #E1E4E8;
    }

    QTableWidget::item:selected {
        background-color: #E8F4FF;
        color: #0078D4;
    }

    QHeaderView::section {
        background-color: #0078D4;
        color: #FFFFFF;
        padding: 10px 8px;
        border: none;
        font-weight: 600;
        font-size: 13px;
    }

    /* Cards & Frames */
    QFrame#Card {
        background-color: #FFFFFF;
        border: 1px solid #E1E4E8;
        border-radius: 8px;
        padding: 20px;
        margin: 5px;
    }

    QFrame#Card:hover {
        border: 2px solid #0078D4;
        padding: 19px;
    }

    /* Tabs */
    QTabWidget::pane {
        border: 1px solid #E1E4E8;
        background-color: #FFFFFF;
        border-radius: 6px;
    }

    QTabBar {
        background-color: #F8F9FA;
        border-bottom: 2px solid #E1E4E8;
    }

    QTabBar::tab {
        background-color: #F8F9FA;
        color: #6C757D;
        padding: 12px 20px;
        margin-right: 4px;
        border: 1px solid transparent;
        font-weight: 600;
        font-size: 13px;
    }

    QTabBar::tab:hover {
        background-color: #EBEBEB;
    }

    QTabBar::tab:selected {
        background-color: #FFFFFF;
        color: #0078D4;
        border-bottom: 3px solid #0078D4;
        margin-bottom: -2px;
    }

    /* Progress Bar */
    QProgressBar {
        background-color: #E1E4E8;
        border: 1px solid #E1E4E8;
        border-radius: 6px;
        text-align: center;
        color: #1A1A1A;
        font-weight: 600;
        height: 24px;
    }

    QProgressBar::chunk {
        background-color: #0078D4;
        border-radius: 4px;
    }

    /* Lists */
    QListWidget {
        background-color: #FFFFFF;
        color: #1A1A1A;
        border: 1px solid #E1E4E8;
        border-radius: 6px;
        outline: none;
        font-size: 13px;
    }

    QListWidget::item {
        padding: 8px 12px;
        border-bottom: 1px solid #F0F0F0;
    }

    QListWidget::item:hover {
        background-color: #F8F9FA;
    }

    QListWidget::item:selected {
        background-color: #E8F4FF;
        color: #0078D4;
        font-weight: 600;
    }

    /* Group Box */
    QGroupBox {
        background-color: #FFFFFF;
        color: #1A1A1A;
        border: 1px solid #E1E4E8;
        border-radius: 6px;
        margin-top: 15px;
        padding-top: 15px;
        padding-left: 10px;
        padding-right: 10px;
        padding-bottom: 10px;
        font-weight: 600;
        font-size: 13px;
    }

    QGroupBox::title {
        subcontrol-origin: margin;
        subcontrol-position: top left;
        left: 12px;
        padding: 0px 4px;
        color: #0078D4;
    }

    /* Scroll Areas & Bars */
    QScrollArea {
        background-color: transparent;
        border: none;
    }

    QScrollBar:vertical {
        background-color: #F8F9FA;
        width: 12px;
        border: none;
    }

    QScrollBar::handle:vertical {
        background-color: #D1D5DB;
        border-radius: 6px;
        min-height: 40px;
    }

    QScrollBar::handle:vertical:hover {
        background-color: #B0B8C1;
    }

    QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
        border: none;
        background: none;
    }

    QScrollBar:horizontal {
        background-color: #F8F9FA;
        height: 12px;
        border: none;
    }

    QScrollBar::handle:horizontal {
        background-color: #D1D5DB;
        border-radius: 6px;
        min-width: 40px;
    }

    QScrollBar::handle:horizontal:hover {
        background-color: #B0B8C1;
    }

    /* Status Bar */
    QStatusBar {
        background-color: #FFFFFF;
        border-top: 1px solid #E1E4E8;
        color: #6C757D;
    }
"""
