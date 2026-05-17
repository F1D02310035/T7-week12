from PySide6.QtWidgets import QWidget, QVBoxLayout
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure


class SalesChartWidget(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)
        self.figure = Figure(figsize=(6, 4), tight_layout=True)
        self.canvas = FigureCanvas(self.figure)
        layout.addWidget(self.canvas)

    def plot(self, df, chart_type):
        self.figure.clear()
        ax = self.figure.add_subplot(111)

        if chart_type == "Bar Chart":
            summary = df.groupby("Product line")["Sales"].sum()
            ax.bar(summary.index, summary.values, color="#2c7be5")
            ax.set_title("Total Penjualan per Kategori Produk")
            ax.set_xlabel("Kategori Produk")
            ax.set_ylabel("Total Penjualan ($)")
            ax.tick_params(axis="x", rotation=20)
            ax.grid(True, alpha=0.25)

        elif chart_type == "Line Chart":
            daily = df.groupby("Date")["Total"].sum().sort_index()
            ax.plot(daily.index, daily.values, marker="o",
                    linewidth=2, color="#00a676")
            ax.set_title("Tren Penjualan Harian")
            ax.set_xlabel("Tanggal")
            ax.set_ylabel("Total Penjualan ($)")
            ax.tick_params(axis="x", rotation=30)
            ax.grid(True, alpha=0.25)

        elif chart_type == "Pie Chart":
            summary = df.groupby("Payment")["Sales"].sum()
            ax.pie(summary.values, labels=summary.index,
                   autopct="%1.1f%%", startangle=90)
            ax.set_title("Distribusi Metode Pembayaran")
            ax.axis("equal")

        elif chart_type == "Histogram":
            ax.hist(df["Rating"], bins=10, color="#e74c3c",
                    edgecolor="white", linewidth=0.8)
            ax.set_title("Distribusi Rating Pelanggan")
            ax.set_xlabel("Rating (1-10)")
            ax.set_ylabel("Jumlah Transaksi")
            ax.grid(True, alpha=0.25)

        self.canvas.draw()

    def get_figure(self):
        return self.figure