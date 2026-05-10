import rclpy
from rclpy.node import Node
import cv2
from sensor_msgs.msg import Image
from cv_bridge import CvBridge

class ZEDPublisher(Node):
    def __init__(self):
        super().__init__('zed_publisher')
        self.publisher = self.create_publisher(Image, 'zed_image', 10)
        self.bridge = CvBridge()

        # ZED genelde video0 veya video1 olur
        self.cap = cv2.VideoCapture(0)

        if not self.cap.isOpened():
            self.get_logger().error("Kamera açılamadı!")
        else:
            self.get_logger().info("ZED publisher başlatıldı.")

        self.timer = self.create_timer(0.03, self.timer_callback)

    def timer_callback(self):
        ret, frame = self.cap.read()
        if not ret:
            self.get_logger().warn("Frame okunamadı")
            return

        msg = self.bridge.cv2_to_imgmsg(frame, encoding='bgr8')
        self.publisher.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    node = ZEDPublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()

