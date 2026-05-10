# ROS 2 Autonomous Rover Lane & Circle Detection (Canavar V3)

This repository contains a professional ROS 2 package (`vision_pkg`) designed for real-time lane and circle detection on an autonomous rover (IKA/Rover). The package integrates traditional computer vision techniques with a custom-trained state-of-the-art **YOLOv8** object detection model.

---

## 🏎️ Project Evolution & Methodology

### 1. Traditional Computer Vision (OpenCV)
In the initial phase, classical image processing algorithms were utilized (Gaussian Blur, Canny Edge Detection, ROI Masking, and Hough Transform). While mathematically sound, rule-based thresholding proved unstable under dynamic lighting and track deformations.

### 2. Simulation & Verification (Gazebo & RViz)
To mitigate hardware risks, the navigation and control algorithms were integrated into **Gazebo** and visualized using **RViz**. This digital twin environment verified the rover's kinematics before physical deployment.

### 3. Deep Learning Paradigm (YOLOv8 + 5-Fold Cross-Validation)
To achieve ultimate environmental robustness, we moved to deep learning. Using a dataset of **4,414 annotated frames**, we trained a custom YOLOv8 model. 
To prevent overfitting and guarantee real-world generalization, we implemented **5-Fold Cross-Validation**, **Cosine Learning Rate Scheduling**, and **Label Smoothing**.

---

## 📊 Model Performance & Metrics

The custom-trained **Canavar V3 (Fold 2)** model achieved outstanding metrics across all validation folds:

| Class | Precision (P) | Recall (R) | mAP50 | mAP50-95 |
| :--- | :---: | :---: | :---: | :---: |
| **Circle (Daire)** | %93.5 | %93.8 | **%96.9** | %84.6 |
| **Lane (Şerıt)** | %62.2 | %75.5 | **%69.7** | %55.1 |
| **Overall Model** | **%77.8** | **%84.6** | **%83.3** | **%68.2** |

### ⚡ Real-Time Speed & Efficiency
* **Inference Speed:** **1.6 ms** per frame (GPU)
* **Total End-to-End Latency:** **3.8 ms** (Capable of running at **260+ FPS** on embedded onboard systems like Jetson Nano/onboard PCs).

---

## 📂 Repository Structure

* `weights/canavar_v3.pt`: The optimal trained weights from Fold 2.
* `vision_pkg/`: Core ROS 2 package containing publishers, subscribers, and inference nodes.
* `.gitignore`: Configured to exclude heavy raw datasets and build caches.

---

## 🚀 Quick Start (ROS 2)

```bash
# Clone the repository into your workspace
cd ~/ros2_ws/src
git clone [https://github.com/emineaslann/serit.model.git](https://github.com/emineaslann/serit.model.git)

# Build the workspace
cd ~/ros2_ws
colcon build --packages-select vision_pkg
source install/setup.bash

# Run the node
ros2 run vision_pkg zed_publisher
