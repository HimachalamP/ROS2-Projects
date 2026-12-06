import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node

from my_interface.msg import Accelerometer

class AccSubscriber(Node):
    """Subscriber example that prints messages to the console"""

    def __init__(self):
        """Constructor"""

        # Call the Node class constructor with the node name
        super().__init__('acc_subscriber')

        # Create a subscription object
        self._subscription = self.create_subscription(
          Accelerometer,
          'my_acc',
          self._listener_callback,
          10
        )

    def _listener_callback(self, msg):
      """Prints message to the console"""
      self.get_logger().info(f"Received message: {msg}")

def main(args=None):
    """Main entrypoint"""

    # Initialize and run node
    try:
        rclpy.init()
        node = AccSubscriber()
        rclpy.spin(node)

    # Catch ctrl+c or shutdown request
    except (KeyboardInterrupt, ExternalShutdownException):
      pass

    # Destroy node (now) and gracefully exit
    finally:
        if node is not None:
          node.destroy_node()
        if rclpy.ok():
          rclpy.shutdown()

if __name__ == '__main__':
    main()