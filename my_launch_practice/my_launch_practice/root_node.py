import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class RootNode(Node):
    def __init__(self):
        super().__init__('root_node')
        self.publisher_ = self.create_publisher(String, 'root_topic', 10)
        self.timer_ = self.create_timer(1.0, self.timer_callback)
        self.counter_ = 0

    def timer_callback(self):
        msg = String()
        msg.data = f'root message {self.counter_}'
        self.publisher_.publish(msg)
        self.get_logger().info(f'Publishing: "{msg.data}"')
        self.counter_ += 1


def main(args=None):
    rclpy.init(args=args)
    node = RootNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
