from collections import deque
from time import monotonic
import rclpy
from rclpy.node import Node
from rclpy.time import Time
from rclpy.duration import Duration
from geometry_msgs.msg import PointStamped, PoseStamped
from nav_msgs.msg import Path
from visualization_msgs.msg import Marker
from tf2_ros import Buffer, TransformListener, TransformException
import tf2_geometry_msgs  # register PointStamped

class Perception(Node):
    def __init__(self):
        super().__init__('perception')
        self.buf = Buffer(node=self)
        self.listener = TransformListener(self.buf,self)
        self.pending = deque(maxlen=100)
        self.poses = deque(maxlen=500)
        self.create_subscription(PointStamped,'/camera/object_position',self.receive,10)
        self.robot = self.create_publisher(PointStamped,'/robot/object_position',10)
        self.world = self.create_publisher(PointStamped,'/odom/object_position',10)
        self.path_pub = self.create_publisher(Path,'/robot/path',10)
        self.markers = self.create_publisher(Marker,'/visualization_marker',10)
        self.create_timer(0.02,self.process)
        self.create_timer(0.1,self.path)

    def receive(self,p):
        self.pending.append((monotonic(),p))

    def process(self):
        for _ in range(len(self.pending)):
            start,p = self.pending.popleft()
            try:
                b = self.buf.transform(p,'base_link')
                o = self.buf.transform(p,'odom')
            except TransformException as exc:
                if monotonic()-start < 2:
                    self.pending.append((start,p))
                else:
                    self.get_logger().warning(f'Dropped point: {exc}')
                continue
            b.header.stamp = o.header.stamp = p.header.stamp
            self.robot.publish(b)
            self.world.publish(o)
            for i in range(2):
                m = Marker()
                m.header, m.ns, m.id = o.header, 'detection', i
                m.pose.orientation.w = 1.
                m.pose.position.x, m.pose.position.y = o.point.x,o.point.y
                m.pose.position.z = o.point.z + i*0.32
                m.color.r,m.color.g,m.color.b,m.color.a = 1.,0.55,0.12,0.9
                m.lifetime = Duration(seconds=2.5).to_msg()
                if i:
                    m.type = Marker.TEXT_VIEW_FACING
                    m.scale.z = 0.1
                    m.text = f'({o.point.x:.2f}, {o.point.y:.2f}) m'
                else:
                    m.type = Marker.CUBE
                    m.scale.x = m.scale.y = m.scale.z = 0.3
                self.markers.publish(m)

    def path(self):
        try:
            t = self.buf.lookup_transform('odom','base_link',Time())
        except TransformException:
            return
        if self.poses:
            prev = self.poses[-1].header.stamp
            if prev == t.header.stamp:
                return
            if Time.from_msg(prev) > Time.from_msg(t.header.stamp):
                self.poses.clear()
        pose = PoseStamped()
        pose.header = t.header
        v = t.transform.translation
        pose.pose.position.x,pose.pose.position.y = v.x,v.y
        pose.pose.orientation = t.transform.rotation
        self.poses.append(pose)
        self.path_pub.publish(Path(header=t.header,poses=list(self.poses)))

def main():
    with rclpy.init():
        rclpy.spin(Perception())
