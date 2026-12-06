from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    """Launch multiple nodes"""

    # Create a launch description
    ld = LaunchDescription()
    nodes = []

    # Publisher node
    nodes.append(Node(
        package='interface_params_launch',
        executable='acc_publisher',
        namespace='ns_acc_pub_sub',
        name='publisher',
    ))

    # Subscriber node 1
    nodes.append(Node(
        package='interface_params_launch',
        executable='acc_subscriber',
        name='subscriber_1',
    ))

    # Subscriber node 2
    nodes.append(Node(
        package='interface_params_launch',
        executable='acc_subscriber',
        namespace='ns_acc_pub_sub',
        name='subscriber_2'
    ))

    # Subscriber node 3
    nodes.append(Node(
        package='interface_params_launch',
        executable='acc_subscriber',
        namespace='ns_acc_pub_sub',
        name='subscriber_3'
    ))

    # Add nodes to launch description
    for node in nodes:
        ld.add_action(node)

    return ld

