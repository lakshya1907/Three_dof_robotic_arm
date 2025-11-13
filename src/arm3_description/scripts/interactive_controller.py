#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState
import threading

class InteractiveArmController(Node):
    def __init__(self):
        super().__init__('interactive_arm_controller')
        
        # Create publisher for joint states
        self.joint_pub = self.create_publisher(JointState, '/joint_states', 10)
        
        # Current joint positions
        self.joint_positions = [0.0, 0.0, 0.0]  # [joint1, joint2, joint3]
        self.joint_names = ['joint1', 'joint2', 'joint3']
        
        # Timer for publishing commands
        self.timer = self.create_timer(0.1, self.publish_joint_states)
        
        self.get_logger().info("Interactive Arm Controller started")
        self.print_instructions()

    def print_instructions(self):
        instructions = """
        Interactive Arm Controller
        --------------------------
        Commands:
        1 - Move Joint 1 to +1.57 rad (90°)
        2 - Move Joint 1 to -1.57 rad (-90°)
        3 - Move Joint 2 to +1.0 rad (57°)
        4 - Move Joint 2 to -1.0 rad (-57°)
        5 - Move Joint 3 to +1.0 rad (57°)
        6 - Move Joint 3 to -1.0 rad (-57°)
        r - Reset all joints to 0
        h - Print this help
        q - Quit
        """
        print(instructions)

    def publish_joint_states(self):
        msg = JointState()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.name = self.joint_names
        msg.position = self.joint_positions
        
        self.joint_pub.publish(msg)

    def set_joint1(self, value):
        self.joint_positions[0] = value
        self.get_logger().info(f"Joint 1 set to: {value:.2f} rad")

    def set_joint2(self, value):
        self.joint_positions[1] = value
        self.get_logger().info(f"Joint 2 set to: {value:.2f} rad")

    def set_joint3(self, value):
        self.joint_positions[2] = value
        self.get_logger().info(f"Joint 3 set to: {value:.2f} rad")

    def reset_joints(self):
        self.joint_positions = [0.0, 0.0, 0.0]
        self.get_logger().info("All joints reset to 0")

def main(args=None):
    rclpy.init(args=args)
    
    controller = InteractiveArmController()
    
    try:
        # Run interactive loop in separate thread
        def user_input_loop():
            while rclpy.ok():
                try:
                    cmd = input("Enter command (h for help): ").strip().lower()
                    
                    if cmd == 'q':
                        print("Shutting down...")
                        rclpy.shutdown()
                        break
                    elif cmd == '1':
                        controller.set_joint1(1.57)  # 90°
                    elif cmd == '2':
                        controller.set_joint1(-1.57)  # -90°
                    elif cmd == '3':
                        controller.set_joint2(1.0)   # 57°
                    elif cmd == '4':
                        controller.set_joint2(-1.0)  # -57°
                    elif cmd == '5':
                        controller.set_joint3(1.0)   # 57°
                    elif cmd == '6':
                        controller.set_joint3(-1.0)  # -57°
                    elif cmd == 'r':
                        controller.reset_joints()
                    elif cmd == 'h':
                        controller.print_instructions()
                    else:
                        print("Unknown command. Press 'h' for help.")
                        
                except (KeyboardInterrupt, EOFError):
                    print("\nShutting down...")
                    rclpy.shutdown()
                    break
        
        # Start user input in separate thread
        input_thread = threading.Thread(target=user_input_loop, daemon=True)
        input_thread.start()
        
        # Spin the node
        rclpy.spin(controller)
        
    except KeyboardInterrupt:
        pass
    finally:
        controller.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
