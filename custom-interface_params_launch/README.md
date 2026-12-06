# ROS 2 Custom Interfaces, Parameters to configure and Launch files

## Overview

The project demonstrates the creating Custom interfaces, configure Parameters and Creating a launch file.

The project includes:

- **publisher_with_params:** Publishes messages using Parameters to a ROS 2 topic and messages from a ROS 2 topic. Provides a custom service that can be requested by another node and sends requests to a custom service server and receives responses.
- **my_interface:** Custom interfaces for Parameters and services
- **my_bringup:** Creating a launch file using python and YAML.

Python implementations are organized as separate ROS 2 packages.

## Prerequisites

- Ubuntu Linux
- ROS 2 installed (Lyrical Luth supported distribution)
- C++ compiler (GCC)
- Python 3
- CMake
- Colcon build tools
- Visual Studio Code (optional)
- WSL2 (optional, for Windows users)

## Installation and Setup

```bash
cd workspace
source install/setup.bash
```

### Build and run python package:


#### Custom Interfaces and Services:
```bash

ros2 pkg create --build-type ament_cmake my_interface

colcon build --packages-select interface_params_launch

ros2 run interface_params_launch acc_publisher
ros2 run interface_params_launch acc_subscriber

ros2 run interface_params_launch publisher_with_params 

ros2 run interface_params_launch publisher_with_params --ros-args -p message:="Hello from ROS2 Params Pkg!" -p timer_period:=3.0

ros2 param set /publisher_with_params message "Run Time Params change!" timer_period 1.0

```

#### Creating a launch file:

```bash

ros2 pkg create --build-type ament_python my_bringup

colcon build --packages-select my_bringup

ros2 launch my_bringup interface_params_launch.py
ros2 launch my_bringup interface_params_launch.yaml

```

## Technologies Used

- ROS 2
- C++ 
- Python
- Ubuntu Linux
- WSL2
- CMake
- Colcon
- Visual Studio Code
- ROS 2 Topics and Services
- ROS 2 Parameters and Launch


## Learning Objectives

Through this project, I aim to understand:

1. Implementing Custom parameters publisher and subscriber nodes.
2. Implementing custom service client and server nodes.
3. Creating a launch file (Python and YAML).

