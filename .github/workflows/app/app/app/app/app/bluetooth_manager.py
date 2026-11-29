
import serial
import serial.tools.list_ports

from PySide6.QtCore import QObject, Signal, QTimer


class BluetoothManager(QObject):

    connection_changed = Signal(bool, str)
    data_received = Signal(str)

    def __init__(self, parent=None):
        super().__init__(parent)

        self.port = None

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.read_data)

    def available_ports(self):
        return [
            item.device
            for item in serial.tools.list_ports.comports()
        ]

    def connect_device(self, port_name, baudrate=9600):

        self.disconnect_device()

        try:
            self.port = serial.Serial(
                port=port_name,
                baudrate=baudrate,
                timeout=0.1,
                write_timeout=1
            )

            self.timer.start(100)
            self.connection_changed.emit(
                True, f"CONNECTED: {port_name}"
            )

        except serial.SerialException as error:
            self.port = None
            self.connection_changed.emit(
                False, f"OFFLINE: {error}"
            )

    def disconnect_device(self):

        self.timer.stop()

        if self.port and self.port.is_open:
            self.port.close()

        self.port = None
        self.connection_changed.emit(
            False, "DISCONNECTED"
        )

    def send_command(self, command):

        if self.port and self.port.is_open:
            try:
                message = command.strip() + "\n"
                self.port.write(message.encode("utf-8"))
                return True

            except serial.SerialException:
                self.disconnect_device()

        return False

    def read_data(self):

        if not self.port or not self.port.is_open:
            return

        try:
            while self.port.in_waiting:
                message = self.port.readline().decode(
                    "utf-8", errors="replace"
                ).strip()

                if message:
                    self.data_received.emit(message)

        except serial.SerialException:
            self.disconnect_device()
          
