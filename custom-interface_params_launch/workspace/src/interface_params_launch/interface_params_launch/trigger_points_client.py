import random

import rclpy
from my_interface.srv import TriggerPoints
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node

from geometry_msgs.msg import Point
from my_interface.srv import TriggerPoints

class TriggerPointsClient(Node):
    """Client example that periodically calls the server"""

    def __init__(self):
        "Constructor"""

        # Call the Node class constructor with the node name
        super().__init__('trigger_points_client')

        # Create a client object
        self._client = self.create_client(TriggerPoints, 'trigger_points')

        # Wait for service
        while not self._client.wait_for_service(timeout_sec=2.0):
            self.get_logger().info('Waiting for service...')

        # Periodically call method
        self._timer = self.create_timer(2.0, self._timer_callback)

    def _timer_callback(self):
        """Fill out request message with random number of requested points"""

        # Fill out request message
        req = TriggerPoints.Request()
        req.num_points = random.randint(1, 10)

        # Send request to server and set callback
        self.future = self._client.call_async(req)
        self.future.add_done_callback(self._response_callback)

    def _response_callback(self, future):
        """Log result when received from server"""
        try:
            resp = future.result()
            points = ", ".join(f"({point.x:.2f}, {point.y:.2f}, {point.z:.2f})"
                               for point in resp.points)
            self.get_logger().info(f"Success: {resp.success}, Points: [{points}]")
        except Exception as e:
            self.get_logger().error(f"{str(e)}")

def main(args=None):
    """Main entrypoint"""

    # Initialize and run node
    try:
        rclpy.init()
        node = TriggerPointsClient()
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        if node is not None:
            node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()

if __name__ == '__main__':
    main()

