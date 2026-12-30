	# launch/display.launch.py
import os
import xacro
 
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node
 
 
def generate_launch_description():
 
    pkg_share = get_package_share_directory('six_dof_robot_support')
 
    # ── 1. Process the Xacro file into a URDF XML string ──────────────
    xacro_file = os.path.join(pkg_share, 'urdf', 'six_dof_robot.urdf.xacro')
    robot_description_xml = xacro.process_file(
        xacro_file,
        mappings={'prefix': ''},      # matches <xacro:arg name="prefix"/>
    ).toxml()
 
    # ── 2. robot_state_publisher ───────────────────────────────────────
    # Subscribes to /joint_states and publishes /tf + /tf_static
    rsp_node = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        output='screen',
        parameters=[{'robot_description': robot_description_xml}],
    )
 
    # ── 3. joint_state_publisher_gui ──────────────────────────────────
    # Provides GUI sliders; publishes sensor_msgs/msg/JointState on /joint_states
    jsp_gui_node = Node(
        package='joint_state_publisher_gui',
        executable='joint_state_publisher_gui',
        output='screen',
    )
 
    # ── 4. RViz2 ──────────────────────────────────────────────────────
    rviz_config = os.path.join(pkg_share, 'rviz', 'six_dof_robot.rviz')
    rviz_node = Node(
        package='rviz2',
        executable='rviz2',
        output='screen',
        # Use saved config if it exists; omit the argument to start with defaults
        arguments=['-d', rviz_config] if os.path.exists(rviz_config) else [],
    )
 
    return LaunchDescription([
        rsp_node,
        jsp_gui_node,
        rviz_node,
    ])