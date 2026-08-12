import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class AggregatorNode(Node):
    def __init__(self):
        super().__init__('aggregator_node')
        self.sub_a_ = self.create_subscription(
            String, 'node_a_topic', self.callback_a, 10)
        self.sub_b_ = self.create_subscription(
            String, 'node_b_topic', self.callback_b, 10)
        self.buffer_a_ = []
        self.buffer_b_ = []
        self.mode_ = 'a'
        self.count_ = 0
        self.batch_size_ = 5
        self.process_timer_ = self.create_timer(0.1, self.process_buffers)

    def callback_a(self, msg):
        self.buffer_a_.append(msg.data)

    def callback_b(self, msg):
        self.buffer_b_.append(msg.data)

    def process_buffers(self):
        buf = self.buffer_a_ if self.mode_ == 'a' else self.buffer_b_
        if not buf:
            return
        data = buf.pop(0)
        self.get_logger().info(f'[{self.mode_} #{self.count_}] "{data}"')
        self.count_ += 1
        if self.count_ >= self.batch_size_:
            self.mode_ = 'b' if self.mode_ == 'a' else 'a'
            self.count_ = 0


def main(args=None):
    rclpy.init(args=args)
    node = AggregatorNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
