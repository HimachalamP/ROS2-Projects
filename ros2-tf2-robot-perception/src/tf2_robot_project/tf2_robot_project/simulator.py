import math
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PointStamped, TransformStamped
from tf2_ros import TransformBroadcaster
from .model import square

class Simulator(Node):
    def __init__(self):
        super().__init__('simulator')
        param = lambda key, default: self.declare_parameter(key, default).value
        self.speed = param('speed', 0.2)
        self.side = param('side_length', 1.)
        hz = param('publish_rate', 10.)
        camera = param('camera_hz', 2.)
        self.xyz = param('optical_xyz', [0., 0., 2.])
        if not (0 < camera <= hz and len(self.xyz)==3 and self.xyz[2]>0):
            raise ValueError('Check optical_xyz and require 0 < camera_hz <= publish_rate')
        square(0., self.speed, self.side)
        self.tf = TransformBroadcaster(self)
        self.pub = self.create_publisher(PointStamped, '/camera/object_position', 10)
        self.start = self.get_clock().now()
        self.next_image = 0.
        self.interval = 1/camera
        self.create_timer(1/hz, self.tick)

    def tick(self):
        now = self.get_clock().now()
        t = (now-self.start).nanoseconds/1e9
        x,y,yaw = square(t, self.speed, self.side)
        m = TransformStamped()
        m.header.stamp = now.to_msg()
        m.header.frame_id, m.child_frame_id = 'odom','base_link'
        m.transform.translation.x, m.transform.translation.y = x,y
        m.transform.rotation.z = math.sin(yaw/2)
        m.transform.rotation.w = math.cos(yaw/2)
        self.tf.sendTransform(m)
        if t >= self.next_image:
            self.next_image += self.interval
            p = PointStamped()
            p.header.stamp = now.to_msg()
            p.header.frame_id = 'camera_optical_frame'
            p.point.x,p.point.y,p.point.z = self.xyz
            self.pub.publish(p)

def main():
    with rclpy.init():
        rclpy.spin(Simulator())
