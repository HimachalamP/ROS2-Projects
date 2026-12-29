from pathlib import Path
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument as Arg
from launch.conditions import IfCondition, UnlessCondition
from launch.substitutions import LaunchConfiguration as C
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue

def generate_launch_description():
    pkg = 'tf2_robot_project'
    root = Path(get_package_share_directory(pkg))
    xml = (root/'urdf/mobile_robot.urdf').read_text()
    clock = {'use_sim_time': ParameterValue(C('replay'),value_type=bool)}
    return LaunchDescription([
        Arg('use_rviz',default_value='true'),
        Arg('replay',default_value='false'),
        Arg('config',default_value=str(root/'config/robot.yaml')),
        Node(package='robot_state_publisher',executable='robot_state_publisher',
             parameters=[clock,{'robot_description':ParameterValue(xml,value_type=str)}]),
        Node(package='joint_state_publisher',executable='joint_state_publisher',
             parameters=[clock],condition=UnlessCondition(C('replay'))),
        Node(package=pkg,executable='simulator',name='simulator',
             parameters=[C('config')],condition=UnlessCondition(C('replay'))),
        Node(package=pkg,executable='perception',parameters=[clock]),
        Node(package='rviz2',executable='rviz2',parameters=[clock],
             arguments=['-d',str(root/'rviz/tf2_robot.rviz')],
             condition=IfCondition(C('use_rviz')))
    ])
