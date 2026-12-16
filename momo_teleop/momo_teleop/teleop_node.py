import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
import sys
import termios
import tty

class HomeWorkNode(Node):
    
    
    def __init__(self):
        super().__init__('momo_teleop')
        self.publisher = self.create_publisher(Twist, '/cmd_vel', 10)
        
    def show_velocity(self, linear_x, angular_z):
        msg = Twist()
        msg.linear.x = float(linear_x)
        msg.angular.z = float(angular_z)
        self.publisher.publish(msg)

def without_enter():
    fd = sys.stdin.fileno()
    old_settings = termios.tcgetattr(fd)
    try: 
        tty.setraw(fd)
        ch = sys.stdin.read(1)
        return ch
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)

def main(args=None):
    rclpy.init(args=args)

    node = HomeWorkNode()
    
    try:
        while rclpy.ok():
            key = without_enter().lower()
            if key == 'w': node.show_velocity(1.0, 0.0)
            elif key == 's': node.show_velocity(-1.0, 0.0)
            elif key == 'a': node.show_velocity(0.0, -1.0)
            elif key == 'd': node.show_velocity(0.0, 1.0)
            elif key == ' ': node.show_velocity(0.0, 0.0)
            elif key == '\x03':
                node.show_velocity(0.0, 0.0)
                break

    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
