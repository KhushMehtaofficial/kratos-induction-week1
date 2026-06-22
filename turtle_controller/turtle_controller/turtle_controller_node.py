import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist


class TurtleController(Node):

    def __init__(self):
        super().__init__('turtle_controller')

        self.publisher_ = self.create_publisher(
            Twist,
            '/cmd_vel',
            10
        )

        timer_period = 0.1
        self.timer = self.create_timer(
            timer_period,
            self.publish_velocity
        )

    def publish_velocity(self):

        msg = Twist()

        msg.linear.x = 0.2
        msg.angular.z = 0.5

        self.publisher_.publish(msg)

        self.get_logger().info(
            'Publishing velocity command'
        )


def main(args=None):

    rclpy.init(args=args)

    node = TurtleController()

    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
