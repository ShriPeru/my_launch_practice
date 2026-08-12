import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class NodeA(Node):
    def __init__(self):
        super().__init__('node_a')
        self.subscription_ = self.create_subscription(
            String, 'root_topic', self.listener_callback, 10)
        self.publisher_ = self.create_publisher(String, 'node_a_topic', 10)

    def listener_callback(self, msg):
        self.get_logger().info(f'Received: "{msg.data}"')
        result = String()
        result.data = msg.data.upper()
        self.publisher_.publish(result)
        self.get_logger().info(f'Publishing: "{result.data}"')


def main(args=None):
    rclpy.init(args=args)
    node = NodeA()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
