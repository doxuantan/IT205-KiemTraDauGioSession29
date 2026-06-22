from abc import ABC, abstractmethod


class BaseVehicle(ABC):
    def __init__(self):
        self.__odometer = 0

    @property
    def odometer(self):
        return self.__odometer

    @abstractmethod
    def calculate_efficiency(self):
        pass

    def drive(self, distance):
        if distance > 0:
            self.__odometer += distance
        else:
            raise ValueError("Số km phải lớn hơn 0!")

    def __lt__(self, other):
        return self.odometer < other.odometer

    @staticmethod
    def validate_license_plate(plate):
        return len(plate) == 9 and plate.startswith("29")


class AutonomousFeature:
    def calculate_efficiency(self):
        return 95.0


class ElectricBus(BaseVehicle):
    def calculate_efficiency(self):
        efficiency = 100 - (self.odometer * 0.005)
        if efficiency < 50:
            return 50.0
        return efficiency


class RoboBus(ElectricBus, AutonomousFeature):
    def calculate_efficiency(self):
        electric_efficiency = ElectricBus.calculate_efficiency(self)
        auto_efficiency = AutonomousFeature.calculate_efficiency(self)

        return (electric_efficiency + auto_efficiency) / 2


def create_vehicle():
    while True:
        plate = input("Nhập biển số xe: ")

        if BaseVehicle.validate_license_plate(plate):
            vehicle = RoboBus()
            print("\nĐăng ký xe thành công!")
            print("\nDanh sách MRO:")
            for cls in RoboBus.__mro__:
                print(cls.__name__)
            return vehicle
        print("Biển số không hợp lệ! (Phải có 9 ký tự và bắt đầu bằng 29)")


def simulate_drive(vehicle):
    if vehicle is None:
        print("Chưa có xe trong hệ thống!")
        return
    try:
        distance = float(input("Nhập số km di chuyển: "))
        vehicle.drive(distance)

        print(f"Tổng km đã đi: {vehicle.odometer:.2f} km")
        print(
            f"Hiệu suất hiện tại: "
            f"{vehicle.calculate_efficiency():.2f}%"
        )

    except ValueError as e:
        print(f"Lỗi: {e}")


def main():
    current_vehicle = None
    while True:
        title = " Smart Transit Menu ".center(50, "=")

        choice = input(f"""
{title}
1. Khởi tạo và đăng ký xe lai RoboBus mới
2. Giả lập vận hành và kiểm tra hiệu suất
3. Thoát
{"=" * 50}
Chọn chức năng: """)
        match choice:
            case "1":
                current_vehicle = create_vehicle()

            case "2":
                simulate_drive(current_vehicle)

            case "3":
                print("Thoát chương trình...")
                break

            case _:
                print("Lựa chọn không hợp lệ!")


if __name__ == "__main__":
    main()