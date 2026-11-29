#!/usr/bin/env python3

from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():

    return LaunchDescription([

        Node(
            package='sally_sensors',
            executable='ultra',
            name='sally_ultra',
            output='screen'
        ),

        Node(
            package='sally_hardware_interface',
            executable='sally_hardware',
            name='sally_hardware',
            output='screen'
        ),

        Node(
            package='sally_control',
            executable='obstacle_avoidance',
            name='obstacle_avoidance',
            output='screen'
        ),

        Node(
            package='sally_control',
            executable='drive_controller',
            name='drive_controller',
            output='screen'
        ),

    ])
