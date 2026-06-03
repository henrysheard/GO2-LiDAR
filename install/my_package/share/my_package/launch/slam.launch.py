from launch import LaunchDescription
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory
import os

def generate_launch_description():

    # Path to the SLAM Toolbox config file
    config_file = os.path.join(
        get_package_share_directory('my_package'),
        'config',
        'mapper_params_online_async.yaml'
    )

    # Scan retimer node
    scan_retimer_node = Node(
        package='my_package',
        executable='scan_retimer',
        name='scan_retimer',
        output='screen',
        parameters=[{'use_sim_time': True}]
    )

    odom__node = Node(
        package='my_package',
        executable='odom',
        name='odom',
        output='screen',
        # parameters=[{'use_sim_time': True}]
    )

    clock_node = Node(
        package='my_package',
        executable='clock_publisher',
        name='clock_publisher',
        output='screen'
    )


    # SLAM Toolbox node
    slam_toolbox_node = Node(
        package='slam_toolbox',
        executable='async_slam_toolbox_node',
        name='slam_toolbox',
        output='screen',
        parameters=[config_file]
    )

    return LaunchDescription([
        clock_node,
        scan_retimer_node,
        odom__node,
        slam_toolbox_node
    ])

