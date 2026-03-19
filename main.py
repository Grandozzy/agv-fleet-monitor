from src.models import Robot, RobotResult

def main():
    print("AGV Fleet Monitor - starting up ....")
    print("models imported successfully.", Robot)

test_robot = Robot(
    id="0001",
    name="RawYaw",
    ip="192.168.16.40",
    username="Yaw",
    key_path="/home/yaw/.ssh/id_ed25519"
)

print(test_robot)

if __name__ == "__main__":
    main()

