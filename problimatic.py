class LoggerMixin:
    def log(self, message):
        print(f"[LOG] {message}")

class Sensor(LoggerMixin):
    def __init__(self, sensor_id, name, current_value):
        self.__sensor_id = sensor_id
        self.__sensor_name = name
        self.__current_value = current_value

    @property
    def sensor_id(self):
        return self.__sensor_id

    @property
    def sensor_name(self):
        return self.__sensor_name

    @property
    def current_value(self):
        return self.__current_value

    @current_value.setter
    def current_value(self, value):
        self.__current_value = value

    def read_value(self):
        raise NotImplementedError("Subclasses must implement read_value()")

class TemperatureSensor(Sensor):
    def read_value(self):
        self.log(f"Reading from {self.sensor_name}")
        return f"{self.current_value} °C"

class PressureSensor(Sensor):
    def read_value(self):
        self.log(f"Reading from {self.sensor_name}")
        return f"{self.current_value} hPa"

class MotionSensor(Sensor):
    def read_value(self):
        self.log(f"Reading from {self.sensor_name}")
        return "Motion Detected" if self.current_value else "No Motion"

class SensorSystem:
    def __init__(self):
        self.sensors = []

    def add_sensor(self, sensor):
        self.sensors.append(sensor)

    def read_all_sensors(self):
        print("--- Sensor Readings ---")
        for sensor in self.sensors:
            print(f"[{sensor.sensor_id}] {sensor.read_value()}")
            print("-" * 20)

sys = SensorSystem()
sys.add_sensor(TemperatureSensor("T01", "Living Room Temp", 24.5))
sys.add_sensor(PressureSensor("P01", "Boiler Pressure", 1013))
sys.add_sensor(MotionSensor("M01", "Front Door", True))

sys.read_all_sensors()