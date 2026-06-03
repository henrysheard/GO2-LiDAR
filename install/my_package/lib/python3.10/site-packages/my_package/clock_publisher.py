#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from rosgraph_msgs.msg import Clock
import time

class WallClockPublisher(Node):
    def __init__(self):
        super().__init__('wall_clock_publisher')
        self.pub = self.create_publisher(Clock, '/clock', 10)
        self.timer = self.create_timer(0.01, self.publish_clock)  # 100 Hz

    def publish_clock(self):
        t = time.time()
        msg = Clock()
        msg.clock.sec = int(t)
        msg.clock.nanosec = int((t - int(t)) * 1e9)
        self.pub.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    node = WallClockPublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
