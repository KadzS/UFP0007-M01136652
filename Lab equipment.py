class LabEquipment:
    def __init__(self, equipment_id, name):
        self._equipment_id = equipment_id
        self._name = name
        self._available = True

    def get_equipment_id(self):
        return self._equipment_id

    def get_name(self):
        return self._name

    def is_available(self):
        return self._available

    def set_name(self, new_name):
        if new_name.strip() == "":
            raise ValueError("Equipment name cannot be empty.")

        self._name = new_name

    def set_available(self, available):
        if not isinstance(available, bool):
            raise ValueError("Availability must be True or False.")

        self._available = available

    def get_type(self):
        return "Equipment"

    def get_info(self):
        if self._available:
            status = "Available"
        else:
            status = "On loan"

        return f"{self._equipment_id}: {self._name} ({status})"


class Laptop(LabEquipment):
    def __init__(self, equipment_id, name, battery_condition):
        super().__init__(equipment_id, name)
        self.__battery_condition = ""
        self.set_battery_condition(battery_condition)

    def get_battery_condition(self):
        return self.__battery_condition

    def set_battery_condition(self, battery_condition):
        valid_conditions = ["Good", "Fair", "Poor"]

        if battery_condition not in valid_conditions:
            raise ValueError("Battery condition must be Good, Fair or Poor.")

        self.__battery_condition = battery_condition

    def get_type(self):
        return "Laptop"

    def get_info(self):
        return f"{super().get_info()} | Battery condition: {self.__battery_condition}"

class ArduinoKit(LabEquipment):
    def __init__(self, equipment_id, name, component_count):
        super().__init__(equipment_id, name)
        self.__component_count = 0
        self.set_component_count(component_count)

    def get_component_count(self):
        return self.__component_count

    def set_component_count(self, component_count):
        if not isinstance(component_count, int) or component_count < 0:
            raise ValueError("Component count must be a non-negative integer.")

        self.__component_count = component_count

    def get_type(self):
        return "Arduino Kit"

    def get_info(self):
        return f"{super().get_info()} | Component count: {self.__component_count}"