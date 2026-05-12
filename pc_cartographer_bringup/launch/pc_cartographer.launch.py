#!/usr/bin/env python3
"""PC 전용 Cartographer: Pi에서 오는 /scan·/tf·/odom 등을 같은 ROS 그래프에서 구독."""

import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, OpaqueFunction
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    pkg_share = get_package_share_directory("pc_cartographer_bringup")
    cartographer_config_dir = os.path.join(pkg_share, "config")

    lua_config = LaunchConfiguration("lua_config")
    use_sim_time = LaunchConfiguration("use_sim_time")
    load_state_filename = LaunchConfiguration("load_state_filename")

    declare_use_sim_time = DeclareLaunchArgument("use_sim_time", default_value="false")
    declare_lua_config = DeclareLaunchArgument(
        "lua_config",
        default_value="robot_cartographer.lua",
        description="Lua 파일명 (이 패키지 share/pc_cartographer_bringup/config 안)",
    )
    declare_load_state_filename = DeclareLaunchArgument(
        "load_state_filename",
        default_value="",
        description="선택: 기존 맵 .pbstream 경로 (로컬라이제이션)",
    )

    def include_cartographer(context):
        load_state = load_state_filename.perform(context).strip()
        args = [
            "-configuration_directory",
            cartographer_config_dir,
            "-configuration_basename",
            lua_config.perform(context),
        ]
        if load_state:
            args.extend(["-load_state_filename", load_state])

        return [
            Node(
                package="cartographer_ros",
                executable="cartographer_node",
                name="cartographer_node",
                output="screen",
                parameters=[{"use_sim_time": use_sim_time}],
                arguments=args,
                remappings=[("scan", "/scan")],
            ),
            Node(
                package="cartographer_ros",
                executable="cartographer_occupancy_grid_node",
                name="cartographer_occupancy_grid_node",
                output="screen",
                parameters=[{"use_sim_time": use_sim_time}],
                arguments=["-resolution", "0.02", "-publish_period_sec", "1.0"],
            ),
        ]

    return LaunchDescription(
        [
            declare_use_sim_time,
            declare_lua_config,
            declare_load_state_filename,
            OpaqueFunction(function=include_cartographer),
        ]
    )
