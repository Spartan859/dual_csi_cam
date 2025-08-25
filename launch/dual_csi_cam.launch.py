# launch/dual_csi_cameras.launch.py

from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    """
    Launch file to start two CSI cameras using gscam.
    - Camera 0 is on sensor-id 0, publishing to /csi0/*
    - Camera 1 is on sensor-id 1, publishing to /csi1/*
    """

    from launch.substitutions import LaunchConfiguration
    from launch.actions import DeclareLaunchArgument

    # 声明可调参数
    declare_width = DeclareLaunchArgument('width', default_value='1280', description='Camera image width')
    declare_height = DeclareLaunchArgument('height', default_value='720', description='Camera image height')
    declare_fps = DeclareLaunchArgument('framerate', default_value='30', description='Camera framerate')

    width = LaunchConfiguration('width')
    height = LaunchConfiguration('height')
    framerate = LaunchConfiguration('framerate')

    # --- Configuration for Camera 0 ---
    gscam_config_0 = [
        'nvarguscamerasrc sensor-id=0 ! video/x-raw(memory:NVMM), width=', width,
        ', height=', height,
        ', framerate=', framerate, '/1 ! nvvidconv ! videoconvert'
    ]
    camera_name_0 = 'csi_cam_0'
    camera_info_url_0 = 'package://gscam/examples/uncalibrated_640x480.ini' # Replace with your calibration file

    # --- Configuration for Camera 1 ---
    gscam_config_1 = [
        'nvarguscamerasrc sensor-id=1 ! video/x-raw(memory:NVMM), width=', width,
        ', height=', height,
        ', framerate=', framerate, '/1 ! nvvidconv ! videoconvert'
    ]
    camera_name_1 = 'csi_cam_1'
    camera_info_url_1 = 'package://gscam/examples/uncalibrated_640x480.ini' # Replace with your calibration file

    # --- Node for Camera 0 ---
    camera_node_0 = Node(
        package='gscam',
        executable='gscam_node',
        name='gscam_node_csi0',
        parameters=[
            {'gscam_config': gscam_config_0},
            {'camera_name': camera_name_0},
            {'camera_info_url': camera_info_url_0},
            {'sync_sink': True},
        ],
        remappings=[
            ('/camera/image_raw', '/csi0/image_raw'),
            ('/camera/camera_info', '/csi0/camera_info'),
        ],
        output='screen'
    )

    # --- Node for Camera 1 ---
    camera_node_1 = Node(
        package='gscam',
        executable='gscam_node',
        name='gscam_node_csi1',
        parameters=[
            {'gscam_config': gscam_config_1},
            {'camera_name': camera_name_1},
            {'camera_info_url': camera_info_url_1},
            {'sync_sink': True},
        ],
        remappings=[
            ('/camera/image_raw', '/csi1/image_raw'),
            ('/camera/camera_info', '/csi1/camera_info'),
        ],
        output='screen'
    )

    # --- Node for Camera 1 ---
    camera_node_1 = Node(
        package='gscam',
        executable='gscam_node',
        name='gscam_node_csi1',  # Unique node name
        parameters=[
            {'gscam_config': gscam_config_1},
            {'camera_name': camera_name_1},
            {'camera_info_url': camera_info_url_1},
            {'sync_sink': True},
        ],
        remappings=[
            ('/camera/image_raw', '/csi1/image_raw'),
            ('/camera/camera_info', '/csi1/camera_info'),
        ],
        output='screen'
    )


    # --- Create the Launch Description ---
    ld = LaunchDescription()
    ld.add_action(declare_width)
    ld.add_action(declare_height)
    ld.add_action(declare_fps)
    ld.add_action(camera_node_0)
    ld.add_action(camera_node_1)

    return ld
