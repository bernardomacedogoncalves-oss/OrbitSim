import sys

from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QComboBox
)

from orbitsim.mission import hohmann_transfer
from orbitsim.planets import SUN_MASS
from orbitsim.solar_system import plot_transfer


PLANETS = {
    "Earth": {
        "orbit": 1.496e11
    },

    "Mars": {
        "orbit": 2.279e11
    },

    "Moon": {
        "orbit": 3.844e8
    }
}


class OrbitSimGUI(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle(
            "OrbitSim Mission Planner 🚀"
        )

        self.setGeometry(
            300,
            300,
            500,
            500
        )


        layout = QVBoxLayout()


        title = QLabel(
            "OrbitSim - Mission Planner 🌌"
        )


        # Origem

        layout.addWidget(
            QLabel("Origin planet:")
        )

        self.origin_box = QComboBox()

        self.origin_box.addItems(
            [
                "Earth"
            ]
        )

        layout.addWidget(
            self.origin_box
        )


        # Destino

        layout.addWidget(
            QLabel("Destination:")
        )

        self.destination_box = QComboBox()

        self.destination_box.addItems(
            [
                "Mars",
                "Moon"
            ]
        )

        layout.addWidget(
            self.destination_box
        )


        # Botão

        self.button = QPushButton(
            "Calculate Mission 🚀"
        )

        self.button.clicked.connect(
            self.calculate_mission
        )

        layout.addWidget(
            self.button
        )


        # Resultado

        self.result = QLabel(
            "Mission results will appear here"
        )

        layout.addWidget(
            self.result
        )


        layout.insertWidget(
            0,
            title
        )


        self.setLayout(
            layout
        )


    def calculate_mission(self):

        origin = (
            self.origin_box.currentText()
        )

        destination = (
            self.destination_box.currentText()
        )


        r1 = PLANETS[origin]["orbit"]

        r2 = PLANETS[destination]["orbit"]


        delta_v, time = hohmann_transfer(
            r1,
            r2,
            SUN_MASS
        )


        self.result.setText(
            f"""
MISSION REPORT 🚀

{origin} → {destination}

Delta-v:
{delta_v/1000:.2f} km/s

Travel time:
{time/86400:.1f} days
"""
        )


        print(
            "Mission calculated"
        )


        # Mostrar transferência Hohmann

        plot_transfer(
            r1,
            r2
        )



if __name__ == "__main__":

    app = QApplication(sys.argv)

    window = OrbitSimGUI()

    window.show()

    sys.exit(
        app.exec()
    )