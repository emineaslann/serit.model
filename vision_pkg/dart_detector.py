import rclpy
from rclpy.node import Node
import cv2
from ultralytics import YOLO  # 1. YOLO'yu içeri alalım

class DartDetector(Node):
    def __init__(self):
        super().__init__("dart_detector")
        self.get_logger().info("Dart Detector Node basladi.")

        # Eski hali: self.model = YOLO('/home/emine/ros2_ws/src/vision_pkg/weights/best.pt')
        self.model = YOLO('/home/emine/ros2_ws/src/vision_pkg/weights/monster_v2_4414.pt')

        # Bilgisayar kamerası genelde 0'dır, hata verirse 2 veya 4 deneyebiliriz
        self.cap = cv2.VideoCapture(2) 
        
        if not self.cap.isOpened():
            self.get_logger().error("Kamera acilamadi!")
            exit()

        self.timer = self.create_timer(0.03, self.loop)

    def loop(self):
        ret, frame = self.cap.read()
        if not ret:
            self.get_logger().warn("Kare okunamadi.")
            return

        # # 3. Şeritleri Tahmin Et kısmındaki imgsz değerini 640 yapıyoruz
        results = self.model.predict(source=frame, imgsz=640, conf=0.5, save=False)

        # 4. Tahminleri görüntünün üzerine çizdir
        annotated_frame = results[0].plot() 

        # Ekranda boyanmış halini görelim
        cv2.imshow("Lane Detection v3", annotated_frame)
        cv2.waitKey(1)

def main(args=None):
    rclpy.init(args=args)
    node = DartDetector()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass

    node.cap.release()
    cv2.destroyAllWindows()
    node.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()
