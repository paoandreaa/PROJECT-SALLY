#!/usr/bin/env python3

from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():

    return LaunchDescription([

        Node(
            package='sally_hardware_interface',
            executable='sally_hardware',
            name='sally_hardware',
            output='screen'
        ),

        Node(
            package='sally_teleop',
            executable='teleop_sally',
            name='sally_teleop',
            output='screen'
        ),

    ])
