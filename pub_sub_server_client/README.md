# ROS 2 Communication Examples – C++ and Python

## Overview

This repository contains practical examples of **Robot Operating System 2 (ROS 2)** communication using both C++ and Python.

The project demonstrates the fundamental ROS 2 communication mechanisms and provides implementations in two programming languages to understand how ROS 2 nodes communicate with each other.

The project includes:

- **Publisher:** Publishes messages to a ROS 2 topic.
- **Subscriber:** Receives messages from a ROS 2 topic.
- **Service Server:** Provides a service that can be requested by another node.
- **Service Client:** Sends requests to a service server and receives responses.

Both C++ and Python implementations are organized as separate ROS 2 packages.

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

### Create package:

```
cd workspace/src

Create Python package : ```ros2 pkg create --build-type ament_python my_py_pkg```

Create C++ package : ```ros2 pkg create --build-type ament_cmake my_cpp_pkg```
```

### Build and run cpp package:

```bash
cd workspace
```

```bash
colcon build --packages-select my_cpp_pkg

source install/setup.bash

ros2 run my_cpp_pkg minimal_publisher    ##**Terminal 1 – C++ Publisher**
ros2 run my_cpp_pkg minimal_subscriber   ##**Terminal 2 – C++ Subscriber**

ros2 run my_cpp_pkg minimal_server       ##**Terminal 3 – C++ Service Server**
ros2 run my_cpp_pkg minimal_client       ##**Terminal 4 – C++ Service Client**
```

### Build and run python package:

```bash
colcon build --packages-select my_py_pkg

source install/setup.bash

ros2 run my_py_pkg minimal_publisher 	##**Terminal 1 – Python Publisher**
ros2 run my_py_pkg minimal_subscriber   ##**Terminal 2 – Python Subscriber**

ros2 run my_py_pkg minimal_server	##**Terminal 3 – Python Service Server**
ros2 run my_py_pkg minimal_client	##**Terminal 4 – Python Service Client**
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
- ROS 2 Topics
- ROS 2 Services
- Publisher–Subscriber Communication
- Client–Server Communication

## Learning Objectives

Through this project, I aim to understand:

1. ROS 2 architecture and node-based communication.
2. Creating and managing ROS 2 packages in C++ and Python.
3. Implementing publisher and subscriber nodes.
4. Understanding topic-based communication.
5. Implementing service client and server nodes.
6. Building and managing ROS 2 workspaces using Colcon.
7. Debugging and monitoring ROS 2 nodes using command-line tools.
8. Comparing ROS 2 development in C++ and Python.
