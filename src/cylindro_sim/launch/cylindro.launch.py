import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    pkg_name = 'cylindro_sim'
    
    # Paths
    pkg_share = get_package_share_directory(pkg_name)
    data_path = os.path.join(pkg_share, 'data')
    scenario_path = os.path.join(pkg_share, 'scenarios', 'cylindro_simulation.scn')

    return LaunchDescription([
        Node(
            package='stonefish_ros2',
            executable='stonefish_simulator',
            name='stonefish_simulator',
            output='screen',
            # Arguments must follow the specific order expected by Stonefish C++ main
            arguments=[
                data_path,           # 1. Path to data (textures/fonts)
                scenario_path,       # 2. Path to scenario file
                '300.0',             # 3. Simulation physics rate
                '1200',              # 4. Window width
                '800',               # 5. Window height
                'low'                # 6. Graphics quality
            ],
            parameters=[{'use_sim_time': True}]
        )
    ])
