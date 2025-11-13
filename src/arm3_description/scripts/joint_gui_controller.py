#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64
from sensor_msgs.msg import JointState
import tkinter as tk
from tkinter import ttk

class JointGUIController(Node):
    def __init__(self):
        super().__init__('joint_gui_controller')
        
        # Create publishers for each joint
        self.joint1_pub = self.create_publisher(Float64, '/joint1_position_controller/commands', 10)
        self.joint2_pub = self.create_publisher(Float64, '/joint2_position_controller/commands', 10)
        self.joint3_pub = self.create_publisher(Float64, '/joint3_position_controller/commands', 10)
        
        # Current joint positions
        self.joint1_pos = 0.0
        self.joint2_pos = 0.0
        self.joint3_pos = 0.0
        
        # Create GUI
        self.create_gui()
        
        self.get_logger().info("Joint GUI Controller started")

    def create_gui(self):
        self.root = tk.Tk()
        self.root.title("3 DOF Arm Joint Controller")
        self.root.geometry("400x300")
        
        # Joint 1 slider
        ttk.Label(self.root, text="Joint 1 (Base)").pack(pady=5)
        self.joint1_slider = ttk.Scale(self.root, from_=-3.14, to=3.14, orient=tk.HORIZONTAL,
                                      command=lambda v: self.on_joint1_change(float(v)))
        self.joint1_slider.set(0.0)
        self.joint1_slider.pack(fill=tk.X, padx=20, pady=5)
        
        # Joint 2 slider
        ttk.Label(self.root, text="Joint 2 (Shoulder)").pack(pady=5)
        self.joint2_slider = ttk.Scale(self.root, from_=-2.0, to=2.0, orient=tk.HORIZONTAL,
                                      command=lambda v: self.on_joint2_change(float(v)))
        self.joint2_slider.set(0.0)
        self.joint2_slider.pack(fill=tk.X, padx=20, pady=5)
        
        # Joint 3 slider
        ttk.Label(self.root, text="Joint 3 (Elbow)").pack(pady=5)
        self.joint3_slider = ttk.Scale(self.root, from_=-2.0, to=2.0, orient=tk.HORIZONTAL,
                                      command=lambda v: self.on_joint3_change(float(v)))
        self.joint3_slider.set(0.0)
        self.joint3_slider.pack(fill=tk.X, padx=20, pady=5)
        
        # Reset button
        ttk.Button(self.root, text="Reset All Joints", command=self.reset_joints).pack(pady=10)
        
        # Quit button
        ttk.Button(self.root, text="Quit", command=self.quit).pack(pady=5)

    def on_joint1_change(self, value):
        self.joint1_pos = value
        self.publish_joint_commands()
        self.get_logger().info(f"Joint 1: {value:.2f}")

    def on_joint2_change(self, value):
        self.joint2_pos = value
        self.publish_joint_commands()
        self.get_logger().info(f"Joint 2: {value:.2f}")

    def on_joint3_change(self, value):
        self.joint3_pos = value
        self.publish_joint_commands()
        self.get_logger().info(f"Joint 3: {value:.2f}")

    def publish_joint_commands(self):
        msg1 = Float64()
        msg2 = Float64()
        msg3 = Float64()
        
        msg1.data = self.joint1_pos
        msg2.data = self.joint2_pos
        msg3.data = self.joint3_pos
        
        self.joint1_pub.publish(msg1)
        self.joint2_pub.publish(msg2)
        self.joint3_pub.publish(msg3)

    def reset_joints(self):
        self.joint1_slider.set(0.0)
        self.joint2_slider.set(0.0)
        self.joint3_slider.set(0.0)
        self.joint1_pos = 0.0
        self.joint2_pos = 0.0
        self.joint3_pos = 0.0
        self.publish_joint_commands()
        self.get_logger().info("All joints reset to 0")

    def quit(self):
        self.root.quit()
        self.root.destroy()
        rclpy.shutdown()

    def spin(self):
        try:
            while rclpy.ok() and self.root.winfo_exists():
                rclpy.spin_once(self, timeout_sec=0.1)
                self.root.update()
        except tk.TclError:
            pass

def main(args=None):
    rclpy.init(args=args)
    
    controller = JointGUIController()
    controller.spin()
    
    controller.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
