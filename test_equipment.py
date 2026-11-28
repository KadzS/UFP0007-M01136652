from LabEquipment import (
    StudyLaptop,
    ArduinoKit,
    Calculator,
    Projector,
    AudioRecorder,
    Cable
)

# Create six different equipment objects
laptop = StudyLaptop("E001", " HP Study Laptop", "Good")
arduino = ArduinoKit("E002", "Arduino Kit", 25)
calculator = Calculator("E003", "Casio Calculator", "Scientific")
projector = Projector("E004", "Classroom Projector", "HDMI")
recorder = AudioRecorder("E005", "Voice Recorder", "MP3")
cable = Cable("E006", "HDMI Cable", "HDMI")

# Store all equipment in one list
equipment_list = [
    laptop,
    arduino,
    calculator,
    projector,
    recorder,
    cable
]

# Display information about each object
for item in equipment_list:
    print(item.get_type())
    print(item.get_info())
    print()