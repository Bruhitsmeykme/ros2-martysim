cmake_minimum_required(VERSION 3.8)
project(cylindro_sim)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

find_package(ament_cmake REQUIRED)

# Install launch files
install(DIRECTORY launch
  DESTINATION share/${PROJECT_NAME}
)

# Install scenario files
install(DIRECTORY scenarios
  DESTINATION share/${PROJECT_NAME}
)

# Install data/mesh files (if you have them)
install(DIRECTORY data
  DESTINATION share/${PROJECT_NAME}
)

ament_package()
