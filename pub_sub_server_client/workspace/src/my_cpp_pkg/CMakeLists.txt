cmake_minimum_required(VERSION 3.20)
project(my_cpp_pkg)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

# find dependencies
find_package(ament_cmake REQUIRED)
find_package(rclcpp REQUIRED)
find_package(example_interfaces REQUIRED)

if(BUILD_TESTING)
  find_package(ament_lint_auto REQUIRED)
  # the following line skips the linter which checks for copyrights
  # comment the line when a copyright and license is added to all source files
  set(ament_cmake_copyright_FOUND TRUE)
  # the following line skips cpplint (only works in a git repo)
  # comment the line when this package is in a git repo and when
  # a copyright and license is added to all source files
  set(ament_cmake_cpplint_FOUND TRUE)
  ament_lint_auto_find_test_dependencies()
endif()

# Define minimal_publisher target and link libraries
add_executable(minimal_publisher src/minimal_publisher.cpp)
target_link_libraries(minimal_publisher
  rclcpp::rclcpp
  ${example_interfaces_TARGETS}
)

# Define minimal_subscriber target and link libraries
add_executable(minimal_subscriber src/minimal_subscriber.cpp)
target_link_libraries(minimal_subscriber
  rclcpp::rclcpp
  ${example_interfaces_TARGETS}
)

# Define minimal_server target and link libraries
add_executable(minimal_server src/minimal_server.cpp)
target_link_libraries(minimal_server
  rclcpp::rclcpp
  ${example_interfaces_TARGETS}
)

# Define minimal_client target and link libraries
add_executable(minimal_client src/minimal_client.cpp)
target_link_libraries(minimal_client
  rclcpp::rclcpp
  ${example_interfaces_TARGETS}
)

# Install binaries to specific folder
install(TARGETS
  minimal_publisher
  minimal_subscriber
  minimal_server
  minimal_client
  DESTINATION lib/${PROJECT_NAME}
)

ament_package()
