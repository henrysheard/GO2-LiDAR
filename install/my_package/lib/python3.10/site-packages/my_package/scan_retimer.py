#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
from rclpy.qos import QoSProfile, ReliabilityPolicy, DurabilityPolicy

class ScanRetimer(Node):
    def __init__(self):
        super().__init__('scan_retimer')

        qos_profile = QoSProfile(
            depth = 50,
            reliability=ReliabilityPolicy.BEST_EFFORT,
            durability=DurabilityPolicy.VOLATILE
        )
        
        # Subscribe to original scan
        self.sub = self.create_subscription(
            LaserScan,
            '/scan',
            self.scan_callback,
            qos_profile
        )

        # Publish retimed scan
        self.pub = self.create_publisher(
            LaserScan,
            '/scan_retimer',
            qos_profile
        )

    def scan_callback(self, init_msg: LaserScan):
        # Just store the latest scan; do not modify in-place
        self.latest_scan = init_msg
        #self.get_logger().info('Got scan')

        msg = LaserScan()
        msg.header = self.latest_scan.header
        msg.angle_min = self.latest_scan.angle_min
        msg.angle_max = self.latest_scan.angle_max
        msg.angle_increment = self.latest_scan.angle_increment
        msg.time_increment = self.latest_scan.time_increment
        msg.scan_time = self.latest_scan.scan_time
        msg.range_min = self.latest_scan.range_min
        msg.range_max = self.latest_scan.range_max
        msg.ranges = list(self.latest_scan.ranges)
        msg.intensities = list(self.latest_scan.intensities)

        # Stamp with sim time
        msg.header.stamp = self.get_clock().now().to_msg()

        self.pub.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    node = ScanRetimer()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()