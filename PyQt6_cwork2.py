import sys 
from PyQt6.QtWidgets import (
    QApplication, QWidget, QLabel, QPushButton,
    QVBoxLayout, QSpinBox, QMessageBox, QProgressBar
)

from PyQt6.QtCore import QTimer

class WaterTimer(QWidget):
    def __init__(self):
        super().__init__()
        self.init_ui()
        
        self.timer = QTimer()
        self.timer.timeout.connect(self.tick)

        self.seconds = 0
        self.int = 0
        self.total = 0
        self.current = 0
        self.pause = False
    
    def init_ui(self):
        self.setWindowTitle("Таймер воды")
        self.resize(400, 300)
        
        self.int_spin = QSpinBox()
        self.int_spin.setRange(1, 60) 
        self.int_spin.setSuffix("мин")       
        
        self.count_spin = QSpinBox()
        self.count_spin.setRange(1, 20)
        
        self.time_label = QLabel("Время: --:--")
        self.reminder_label = QLabel("Напоминание 0 / 0")
        self.status_label = QLabel("Статус ожидание")
        
        self.progress = QProgressBar()
        
        self.start_btn = QPushButton("Старт")
        self.pause_btn = QPushButton("Пауза")
        self.reset_btn = QPushButton("Сброс")
        
        self.pause_btn.setEnabled(False)
        
        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("Интервал"))
        layout.addWidget(self.int_spin)
        layout.addWidget(QLabel("Количество напоминаний:"))
        layout.addWidget(self.count_spin)
        layout.addWidget(self.time_label)
        layout.addWidget(self.reminder_label)
        layout.addWidget(self.status_label)
        layout.addWidget(self.progress)
        layout.addWidget(self.start_btn)
        layout.addWidget(self.pause_btn)
        layout.addWidget(self.reset_btn)
        
        self.start_btn.clicked.connect(self.start)
        self.pause_btn.clicked.connect(self.paus)
        self.reset_btn.clicked.connect(self.reset)
        
    def start(self):
        self.int = self.int_spin.value() * 60
        self.seconds = self.int
        self.total = self.count_spin.value()
        self.current = 1

        self.progress.setMaximum(self.int)
        self.progress.setValue(0)

        self.status_label.setText("Статус: Работа")
        self.pause_btn.setEnabled(True)
        self.pause = False

        self.timer.start(1000)
        
    def tick(self):
        self.seconds -= 1
        self.progress.setValue(self.int - self.seconds)

        m = self.seconds // 60
        s = self.seconds % 60
        self.time_label.setText(f"Время: {m:02d}:{s:02d}")
        self.reminder_label.setText(
            f"Напоминание: {self.current} / {self.total}"
        )

        if self.seconds == 0:
            QMessageBox.information(self, "Вода", "Пора выпить воды")

            if self.current == self.total:
                QMessageBox.information(self, "Готово", "Все напоминания выполнены")
                self.reset()
                return

            self.current += 1
            self.seconds = self.int
            self.progress.setValue(0)

    def paus(self):
        if not self.pause:
            self.timer.stop()
            self.status_label.setText("Статус: Пауза")
            self.pause_btn.setText("Продолжить")
            self.pause = True
        else:
            self.timer.start(1000)
            self.status_label.setText("Статус: Работа")
            self.pause_btn.setText("Пауза")
            self.pause = False

    def reset(self):
        self.timer.stop()
        self.time_label.setText("Время: --:--")
        self.reminder_label.setText("Напоминание: 0 / 0")
        self.status_label.setText("Статус: Ожидание")
        self.progress.setValue(0)
        self.pause_btn.setEnabled(False)
        self.pause_btn.setText("Пауза")


app = QApplication(sys.argv)
window = WaterTimer()
window.show()
sys.exit(app.exec())
