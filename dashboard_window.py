from pathlib import Path
from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QComboBox, QPushButton, QTableWidget,
    QTableWidgetItem, QFileDialog, QMessageBox, QFrame, QSplitter
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont

from data_loader import (
    load_sales_data, get_branches, get_product_lines,
    filter_data
)
from chart_widget import SalesChartWidget


class DashboardWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("DASHBOARD PENJUALAN SUPERMARKET")
        self.resize(1100, 700)

        csv_path = Path(__file__).parent / "data" / "SuperMarket_Analysis.csv"
        self.df = load_sales_data(csv_path)

        self.setup_ui()
        self.update_dashboard()

    def setup_ui(self):
        central = QWidget()
        main_layout = QVBoxLayout(central)
        main_layout.setSpacing(8)
        main_layout.setContentsMargins(12, 12, 12, 12)
        self.setCentralWidget(central)

        header = QLabel("DASHBOARD PENJUALAN SUPERMARKET")
        header.setAlignment(Qt.AlignCenter)
        font = QFont()
        font.setPointSize(16)
        font.setBold(True)
        header.setFont(font)
        header.setStyleSheet(
            "color: white; background-color: #e91e8c;"
            "padding: 12px; border-radius: 6px;"
        )
        main_layout.addWidget(header)

        filter_layout = QHBoxLayout()

        filter_layout.addWidget(QLabel("Cabang:"))
        self.combo_branch = QComboBox()
        self.combo_branch.addItems(get_branches(self.df))
        self.combo_branch.currentTextChanged.connect(self.update_dashboard)
        filter_layout.addWidget(self.combo_branch)

        filter_layout.addWidget(QLabel("Kategori Produk:"))
        self.combo_product = QComboBox()
        self.combo_product.addItems(get_product_lines(self.df))
        self.combo_product.currentTextChanged.connect(self.update_dashboard)
        filter_layout.addWidget(self.combo_product)

        filter_layout.addWidget(QLabel("Jenis Chart:"))
        self.combo_chart = QComboBox()
        self.combo_chart.addItems(["Bar Chart", "Pie Chart", "Histogram"])
        self.combo_chart.currentTextChanged.connect(self.update_dashboard)
        filter_layout.addWidget(self.combo_chart)

        filter_layout.addStretch()

        btn_refresh = QPushButton("Refresh")
        btn_refresh.setStyleSheet(
            "QPushButton { background-color: #e91e8c; color: white;"
            "border-radius: 8px; padding: 10px 20px;"
            "font-weight: bold; font-size: 13px; }"
            "QPushButton:hover { background-color: #c2185b; }"
        )
        btn_refresh.clicked.connect(self.update_dashboard)
        filter_layout.addWidget(btn_refresh)

        btn_export = QPushButton("Export Chart")
        btn_export.setStyleSheet(
            "QPushButton { background-color: #e91e8c; color: white;"
            "border-radius: 8px; padding: 10px 20px;"
            "font-weight: bold; font-size: 13px; }"
            "QPushButton:hover { background-color: #c2185b; }"
        )
        btn_export.clicked.connect(self.export_chart)
        filter_layout.addWidget(btn_export)

        main_layout.addLayout(filter_layout)

        cards_layout = QHBoxLayout()
        cards_layout.setSpacing(10)

        self.card_transaksi = self._make_card("Total Transaksi", "0")
        self.card_pendapatan = self._make_card("Total Pendapatan", "$0")
        self.card_rating = self._make_card("Rata-rata Rating", "0.0")
        self.card_terlaris = self._make_card("Produk Terlaris", "-")

        cards_layout.addWidget(self.card_transaksi)
        cards_layout.addWidget(self.card_pendapatan)
        cards_layout.addWidget(self.card_rating)
        cards_layout.addWidget(self.card_terlaris)
        main_layout.addLayout(cards_layout)

        splitter = QSplitter(Qt.Horizontal)

        table_panel = QWidget()
        table_layout = QVBoxLayout(table_panel)
        table_layout.setContentsMargins(0, 0, 0, 0)
        lbl_table = QLabel("DATA MENTAH")
        lbl_table.setStyleSheet("font-weight: bold; font-size: 13px; padding: 4px;")
        table_layout.addWidget(lbl_table)
        self.table = QTableWidget()
        self.table.setAlternatingRowColors(True)
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.table.setStyleSheet(
            "QTableWidget { font-size: 11px; }"
            "QHeaderView::section { background-color: #e91e8c;"
            "color: white; padding: 4px; }"
        )
        table_layout.addWidget(self.table)
        splitter.addWidget(table_panel)

        chart_panel = QWidget()
        chart_layout = QVBoxLayout(chart_panel)
        chart_layout.setContentsMargins(0, 0, 0, 0)
        lbl_chart = QLabel("VISUALISASI CHART")
        lbl_chart.setStyleSheet("font-weight: bold; font-size: 13px; padding: 4px;")
        chart_layout.addWidget(lbl_chart)
        self.chart = SalesChartWidget()
        chart_layout.addWidget(self.chart)
        splitter.addWidget(chart_panel)

        splitter.setSizes([580, 520])
        splitter.setHandleWidth(0)
        splitter.setChildrenCollapsible(False)
        for i in range(splitter.count()):
            splitter.handle(i).setEnabled(False)
        main_layout.addWidget(splitter, stretch=1)

    def _make_card(self, title, value):
        card = QFrame()
        card.setStyleSheet(
            "QFrame { background: #fce4ec; border-radius: 8px;"
            "border: 2px solid #f48fb1; }"
        )
        layout = QVBoxLayout(card)
        layout.setSpacing(4)
        layout.setContentsMargins(10, 10, 10, 10)

        lbl_title = QLabel(title)
        lbl_title.setAlignment(Qt.AlignCenter)
        lbl_title.setStyleSheet(
            "color: #880e4f; font-size: 11px; font-weight: bold; border: none;"
        )

        lbl_value = QLabel(value)
        lbl_value.setAlignment(Qt.AlignCenter)
        font = QFont()
        font.setPointSize(13)
        font.setBold(True)
        lbl_value.setFont(font)
        lbl_value.setStyleSheet("color: #c2185b; border: none;")

        layout.addWidget(lbl_title)
        layout.addWidget(lbl_value)

        card._value_label = lbl_value
        return card

    def update_dashboard(self):
        branch = self.combo_branch.currentText()
        product = self.combo_product.currentText()
        chart_type = self.combo_chart.currentText()

        filtered_df = filter_data(self.df, branch, product)

        self.update_summary(filtered_df)
        self.update_table(filtered_df)
        self.chart.plot(filtered_df, chart_type)

    def update_summary(self, df):
        total = df["Sales"].sum()
        jumlah = len(df)
        rating = df["Rating"].mean()
        terlaris = df["Product line"].value_counts().idxmax() if len(df) > 0 else "-"

        self.card_transaksi._value_label.setText(str(jumlah))
        self.card_pendapatan._value_label.setText(f"${total:,.2f}")
        self.card_rating._value_label.setText(f"{rating:.2f}")
        self.card_terlaris._value_label.setText(str(terlaris))

    def update_table(self, df):
        cols = ["Invoice ID", "Branch", "City", "Customer type",
                "Gender", "Product line", "Sales", "Payment", "Rating"]
        df_show = df[cols].reset_index(drop=True)

        self.table.setRowCount(len(df_show))
        self.table.setColumnCount(len(cols))
        self.table.setHorizontalHeaderLabels(cols)

        for row in range(len(df_show)):
            for col, col_name in enumerate(cols):
                value = df_show.iloc[row, col]
                if isinstance(value, float):
                    item = QTableWidgetItem(f"{value:.2f}")
                else:
                    item = QTableWidgetItem(str(value))
                item.setTextAlignment(Qt.AlignCenter)
                self.table.setItem(row, col, item)

        self.table.resizeColumnsToContents()

    def export_chart(self):
        path, _ = QFileDialog.getSaveFileName(
            self, "Simpan Chart", "chart_export.png", "PNG Image (*.png)"
        )
        if path:
            self.chart.get_figure().savefig(path, dpi=150, bbox_inches="tight")
            QMessageBox.information(self, "Berhasil",
                                    f"Chart berhasil disimpan ke:\n{path}")