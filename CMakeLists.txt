cmake_minimum_required(VERSION 3.8)
project(six_dof_robot_support)

# find dependencies
find_package(ament_cmake REQUIRED)

# Install every data directory into the package share folder
install(
  DIRECTORY urdf meshes launch rviz
  DESTINATION share/${PROJECT_NAME}
)

ament_package()
