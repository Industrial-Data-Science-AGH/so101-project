import sys
import select
import termios
import tty

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist

# klawisz -> (prędkość do przodu, prędkość obrotu)
KEYS = {
    'w': (2.0, 0.0),   # przód
    's': (-2.0, 0.0),  # tył
    'a': (0.0, 2.0),   # obrót w lewo
    'd': (0.0, -2.0),  # obrót w prawo
    ' ': (0.0, 0.0),   # stop
}


class MomoTeleop(Node):
    def __init__(self):
        super().__init__('momo_teleop')
        # publisher: wysyła wiadomości Twist na temat /cmd_vel
        self.pub = self.create_publisher(Twist, '/cmd_vel', 10)

    def send(self, linear, angular):
        msg = Twist()
        msg.linear.x = linear
        msg.angular.z = angular
        self.pub.publish(msg)


def get_key(settings):
    """Czyta jeden klawisz bez wciskania Enter."""
    tty.setraw(sys.stdin.fileno())
    ready, _, _ = select.select([sys.stdin], [], [], 0.1)
    key = sys.stdin.read(1) if ready else ''
    termios.tcsetattr(sys.stdin, termios.TCSADRAIN, settings)
    return key


def main():
    settings = termios.tcgetattr(sys.stdin)
    rclpy.init()
    node = MomoTeleop()
    print('W/S - przód/tył, A/D - obrót, spacja - stop, Q - wyjście')
    try:
        while rclpy.ok():
            key = get_key(settings).lower()
            if key in ('q', '\x03'):  # q albo Ctrl+C
                break
            if key in KEYS:
                node.send(*KEYS[key])
    finally:
        node.send(0.0, 0.0)  # zatrzymaj robota przy wyjściu
        termios.tcsetattr(sys.stdin, termios.TCSADRAIN, settings)
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()