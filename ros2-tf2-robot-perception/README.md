# ROS 2 TF2 mobile robot | 3D coordinate transformation and visualization

Follow a simulated camera measurement through a moving robot’s TF tree. The robot drives a square in RViz2 while the camera reports a point two metres straight ahead. The point stays fixed relative to the robot and moves in the odometry frame.

**Package** `tf2_robot_project` · **Target** ROS 2 Lyrical · **Tools** Python, TF2, URDF, RViz2, rosbag2

[Quick start](#2-quick-start) · [System architecture](#3-final-system-architecture) · [TF tree](#32-final-tf-tree) · [Testing](#6-testing) · [Replay](#7-record-and-replay)

## 1. What the demo shows

- Transform a timestamped `PointStamped` from `camera_optical_frame` into `base_link` and `odom`.
- Visualize the robot, its latest 500 path samples, an object marker and a coordinate label.
- Compare three representations of one measurement at the same timestamp.
- Record inputs and replay them through the perception node.

The simulator calculates poses directly and turns instantly at each corner. Wheel joints stay at zero. LiDAR and IMU links represent mounting positions only. The camera supplies synthetic 3D coordinates, so no camera hardware, trained model or Gazebo installation is required.

## 2. Quick start

Use Linux with ROS 2 Lyrical, Python 3, colcon and initialized rosdep. Place the package under `$HOME/ws/src/tf2_robot_project` so that `package.xml` is directly inside that directory.

```bash
source /opt/ros/lyrical/setup.bash
cd "$HOME/ws"
rosdep install --from-paths src --ignore-src -r -y
colcon build --symlink-install --packages-select tf2_robot_project
source install/setup.bash
ros2 launch tf2_robot_project tf2_robot.launch.py
```

In each additional terminal, run the following first.

```bash
source /opt/ros/lyrical/setup.bash
source "$HOME/ws/install/setup.bash"
```

Use the same ROS domain in all terminals. The default works. To isolate the demo from other experiments, run `export ROS_DOMAIN_ID=38` in every terminal before starting any nodes.

**First check** — Set RViz2 Fixed Frame to `odom`. The default 1 m square takes 20 seconds at 0.2 m/s. Watch for a cyan path and an orange cube. For terminal-only operation, append `use_rviz:=false` to the launch command.

## 3. Final system architecture

The launch file starts the live system below. The simulator timestamps the robot pose and camera sample together. The perception node queues measurements for up to two seconds while waiting for the corresponding TF data.

```mermaid
flowchart TD
    YAML["config/robot.yaml"] --> SIM["Simulator"]
    URDF["urdf/mobile_robot.urdf"] --> RSP["Robot State Publisher"]
    JSP["Joint State Publisher"] -->|/joint_states| RSP
    RSP -->|Fixed mounts| STATIC["/tf_static"]
    RSP -->|Wheel poses| TF["/tf"]
    SIM -->|Robot pose| TF
    SIM --> CAM["/camera/object_position"]
    STATIC --> BUF["TF2 buffer in perception"]
    TF --> BUF
    CAM --> P["Perception node"]
    BUF --> P
    P --> BASE["/robot/object_position"]
    P --> WORLD["/odom/object_position"]
    P --> PATH["/robot/path"]
    P --> MARK["/visualization_marker"]
    BASE --> RV["RViz2"]
    WORLD --> RV
    PATH --> RV
    MARK --> RV
    CAM --> RV
    RSP -->|/robot_description| RV
```

RViz2 also listens to TF directly. The `verify` executable runs separately so you can test the system without opening RViz2.

### 3.1 Node responsibilities

| Component | Role |
|---|---|
| `simulator` | Uses the square trajectory in `model.py` and publishes robot poses and camera points |
| `joint_state_publisher` | Supplies default wheel positions during live simulation |
| `robot_state_publisher` | Reads the URDF and publishes fixed sensor and movable wheel transforms |
| `perception` | Transforms points, preserves measurement stamps and publishes the path and markers |
| `rviz2` | Loads `rviz/tf2_robot.rviz` when enabled |
| `verify` | Checks matching timestamps, expected coordinates, path movement and marker types |

### 3.2 Final TF tree

Arrows run from parent to child. The simulator owns the dynamic `odom` to `base_link` transform. Robot State Publisher owns the relationships below `base_link`. Stop older standalone TF broadcasters before launching this package.

```mermaid
flowchart TD
    O["odom"] -->|Dynamic pose| B["base_link"]
    B -->|Continuous| L["left_wheel_link"]
    B -->|Continuous| R["right_wheel_link"]
    B -->|Fixed| C["camera_link"]
    B -->|Fixed| S["laser_link"]
    B -->|Fixed| I["imu_link"]
    C -->|Fixed optical rotation| F["camera_optical_frame"]
```

| Child frame | Parent frame | Translation in metres | Rotation |
|---|---|---|---|
| `camera_link` | `base_link` | (0.30, 0, 0.15) | Yaw +45° |
| `camera_optical_frame` | `camera_link` | (0, 0, 0) | Roll −90°, yaw −90° |
| `laser_link` | `base_link` | (0.10, 0, 0.25) | Identity |
| `imu_link` | `base_link` | (0, 0, 0.05) | Identity |

## 4. Worked example

The optical frame uses X right, Y down and Z forward. The camera body uses X forward, Y left and Z up. A point on the optical Z-axis becomes a point on the camera body's X-axis.

| Frame | Expected XYZ in metres |
|---|---|
| `camera_optical_frame` | (0, 0, 2) |
| `camera_link` | (2, 0, 0) |
| `base_link` | (1.7142, 1.4142, 0.1500) |
| `odom` when the robot is at (1, 0.4) with yaw 90° | (−0.4142, 2.1142, 0.1500) |

The camera's 45° yaw gives equal forward and left offsets of √2 m. The mounting translation adds 0.30 m forward and 0.15 m upward. In RViz2, hide the cube and toggle the three point displays individually. At matching timestamps their centres should coincide.

## 5. Configuration

Launch arguments are `use_rviz` (default `true`), `replay` (default `false`) and `config` (default `config/robot.yaml`). The simulator reads the YAML at startup.

```yaml
simulator:
  ros__parameters:
    speed: 0.2
    side_length: 1.0
    publish_rate: 10.0
    camera_hz: 2.0
    optical_xyz: [0.0, 0.0, 2.0]
```

Use metres, seconds and floating-point values. Speed can be zero. Side length and optical depth must be positive. Keep the camera rate above zero and at or below the simulation rate. The marker expires after 2.5 seconds without an update.

To try a 16-second lap, copy the YAML, set `speed: 0.5` and `side_length: 2.0`, then restart with the custom file.

```bash
cp "$HOME/ws/src/tf2_robot_project/config/robot.yaml" "$HOME/fast_robot.yaml"
nano "$HOME/fast_robot.yaml"
ros2 launch tf2_robot_project tf2_robot.launch.py config:="$HOME/fast_robot.yaml"
```

## 6. Testing

### Offline checks

From the repository root with Python 3 and PyYAML installed, run the six checks for trajectory, camera geometry, TF hierarchy, configuration, syntax and replay launch conditions.

```bash
python3 -m unittest discover -s test -v
```

### Live integration check

Keep the default live launch running. In another sourced terminal, run the verifier.

```bash
ros2 run tf2_robot_project verify
```

The check requires at least three timestamp-matched detections, the expected frame IDs, coordinate error below 0.0001 m, a moving path and both cube and text markers. It exits with a nonzero status on a mismatch or a 15-second timeout. Use the default camera point and a moving robot.

## 7. Record and replay

While the live system runs, record at least 25 seconds of input in another sourced terminal. Stop recording with Ctrl+C.

```bash
cd "$HOME/ws"
ros2 bag record -o square_run --topics /tf /camera/object_position
```

Inspect the bag, stop the live launch and start the replay configuration.

```bash
cd "$HOME/ws"
ros2 bag info square_run
ros2 launch tf2_robot_project tf2_robot.launch.py replay:=true
```

In a second sourced terminal, start playback.

```bash
cd "$HOME/ws"
ros2 bag play square_run --clock
```

Replay disables the simulator and Joint State Publisher. Recorded dynamic TF includes the wheels. Robot State Publisher regenerates static TF from the same URDF. Perception recomputes the outputs using the playback clock. Restart the replay launch between runs to clear history.

## 8. Troubleshooting

| Symptom | Check |
|---|---|
| Nodes are missing | Source the workspace in every terminal and compare `printenv ROS_DOMAIN_ID` |
| Robot appears stationary | Set RViz2 Fixed Frame to `odom` and inspect `ros2 run tf2_ros tf2_echo odom base_link` |
| Camera point looks wrong | Check `ros2 run tf2_ros tf2_echo base_link camera_link` for the 45° yaw |
| No markers | Inspect `ros2 topic echo /visualization_marker --once` and enable the Marker display |
| Unexpected TF jumps | Stop older broadcasters and inspect `ros2 topic info /tf --verbose` |
| Replay is idle | Confirm the bag is playing with `--clock` and check `ros2 topic echo /clock --once` |
