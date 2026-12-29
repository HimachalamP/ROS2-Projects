"""Live acceptance check for the stock configuration."""
import math
import time
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PointStamped
from nav_msgs.msg import Path
from visualization_msgs.msg import Marker
from tf2_ros import Buffer, TransformListener, TransformException
from rclpy.time import Time

def main():
    with rclpy.init():
        n = Node('phase8_check')
        buf = Buffer()
        listener = TransformListener(buf,n)
        points = {k:{} for k in ('camera','robot','odom')}
        paths, markers = [], set()
        for k in points:
            def save(p,key=k):
                points[key][Time.from_msg(p.header.stamp).nanoseconds] = p
            n.create_subscription(PointStamped,f'/{k}/object_position',save,10)
        n.create_subscription(Path,'/robot/path',lambda p: paths.append(p),10)
        n.create_subscription(Marker,'/visualization_marker',lambda m: markers.add(m.type),10)
        passed = set()
        end = time.monotonic()+15
        while time.monotonic()<end:
            rclpy.spin_once(n,timeout_sec=0.1)
            common = set.intersection(*(set(d) for d in points.values()))
            for stamp in common-passed:
                a,b,o = [d[stamp] for d in points.values()]
                try:
                    tf = buf.lookup_transform('odom','base_link',Time.from_msg(a.header.stamp))
                except TransformException:
                    continue
                q,t = tf.transform.rotation,tf.transform.translation
                yaw = 2*math.atan2(q.z,q.w)
                x,y = .3+math.sqrt(2),math.sqrt(2)
                for msg,frame,expected in [
                    (a,'camera_optical_frame',(0,0,2)),
                    (b,'base_link',(x,y,.15)),
                    (o,'odom',(t.x+x*math.cos(yaw)-y*math.sin(yaw),
                               t.y+x*math.sin(yaw)+y*math.cos(yaw),.15))]:
                    actual = (msg.point.x,msg.point.y,msg.point.z)
                    if msg.header.frame_id != frame or not math.dist(actual,expected)<1e-4:
                        raise SystemExit(f'FAIL {frame}: expected {expected}, got {msg}')
                passed.add(stamp)
            if len(passed)>=3 and paths and {Marker.CUBE,Marker.TEXT_VIEW_FACING}<=markers:
                p=paths[-1]
                if p.header.frame_id=='odom' and 2<=len(p.poses)<=500:
                    xy={(round(v.pose.position.x,2),round(v.pose.position.y,2)) for v in p.poses}
                    if len(xy)>1:
                        print('PASS: 3 matched detections, base and odom math, moving path and both markers')
                        return
        raise SystemExit(f'FAIL timeout: matched={len(passed)}, paths={len(paths)}, markers={markers}')
