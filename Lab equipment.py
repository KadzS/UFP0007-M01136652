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
    