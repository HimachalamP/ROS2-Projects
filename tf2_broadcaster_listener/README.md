# ROS 2 TF2 Broadcaster and Listener

## Overview

This project demonstrates the implementation of TF2 (Transform Library) in ROS 2 using Python. It covers broadcasting and listening to coordinate frame transformations between different frames in a ROS 2 environment.

The project illustrates how to publish transformations between a parent frame and a child frame using tf2_ros::TransformBroadcaster and retrieve transformation data using tf2_ros::TransformListener.

It provides a practical understanding of coordinate frame relationships, translation, rotation, quaternions, and transform lookup in ROS 2 applications.

## Key Features

- Implemented a TF2 broadcaster using Python.
- Implemented a TF2 listener to receive transformations.
- Published dynamic transformations between parent and child coordinate frames.
- Retrieved transformations using the TF2 buffer.
- Worked with translation (X, Y, Z) and rotation (quaternions).
- Used ROS 2 nodes, topics, and transform communication.
- Configured and executed the project using ROS 2 launch files.

## Installation and Setup


### Build and run python package:

```bash

ros2 pkg create --build-type ament_python my_tf2_py

colcon build --packages-select my_tf2_py

source install/setup.bash

```

#### Creating a launch file and run:

```bash

ros2 pkg create --build-type ament_python my_tf2_turtle_launch

colcon build --packages-select my_tf2_turtle_launch

source install/setup.bash

ros2 launch my_tf2_turtle_launch my_tf2_turtle_launch.yaml 


```
