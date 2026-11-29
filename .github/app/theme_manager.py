
class RadarData:

    def __init__(self):
        self.distance = 0.0
        self.angle = 90
        self.targets = []
        self.history = []

    def process_message(self, message):
        """
        Expected Arduino format:
        RADAR,angle,distance
        Example:
        RADAR,90,25.4
        """

        try:
            parts = message.strip().split(",")

            if len(parts) != 3:
                return False

            if parts[0].upper() != "RADAR":
                return False

            angle = int(parts[1])
            distance = float(parts[2])

            if not 0 <= angle <= 180:
                return False

            if distance < 0:
                return False

            self.angle = angle
            self.distance = distance

            reading = {
                "angle": angle,
                "distance": distance
            }

            self.history.append(reading)
            self.history = self.history[-100:]

            if distance > 0:
                self.targets = [reading]
            else:
                self.targets = []

            return True

        except (ValueError, TypeError):
            return False

    def get_reading(self):
        return {
            "angle": self.angle,
            "distance": self.distance
        }

    def get_history(self):
        return self.history

    def get_targets(self):
        return self.targets
      
