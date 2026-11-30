# PROJECT SALLY 🚙

*SALLY* is an educational mobile robotics project developed using **ROS 2**. The project integrates motor control, servo-based steering, a two-degree-of-freedom neck mechanism, and ultrasonic sensing for obstacle detection. 

The project explores both manual teleoperation and autonomous obstacle avoidance, using modular ROS 2 architecture that allows the different hardware components and software functionalities to communicate through topics and custom messages. 

<p align="center">
  <img src="sally/public/img/sally_render.png" alt="Vista frontal" width="460" />
  <img src="sally/public/img/sally_render_2.png" alt="Vista lateral" width="460" />
</p>
<p align="center">
  <sub><em>3D CAD model and renders designed in SolidWorks.</em></sub>
</p>


## Technologies

- ROS 2 Jazzy
- Ubuntu 24.04 LTS
- Python 3
- Raspberry Pi
- PCA9685 PWM Driver

## Project Structure

The project is organized into six **ROS 2** packages, each responsible for a specific functionality.

### Workspace Structure

```text
sally_ws/
└── src/
    ├── sally/
    ├── sally_bring_up/
    │   └── launch/
    │       ├── sally_automatic_control.launch.py
    │       └── sally_manual_control.launch.py
    ├── sally_control/
    │   ├── obstacle_avoidance.py
    │   └── drive_controller.py
    ├── sally_hardware_interface/
    │   └── serial_bridge.py
    ├── sally_msgs/
    │   └── msg/
    │       ├── ServoHead.msg
    │       └── CarMovement.msg
    ├── sally_sensors/
    │   └── ultra.py
    ├── sally_teleop/
    │   ├── teleop_sally.py
    │   └── sally_teleop_pca.py
    ├── install_python_dependencies.sh
    └── requirements-hardware.txt
```


        
### Package Description 

| Package                    | Description                                                               |
| -------------------------- | ------------------------------------------------------------------------- |
| `sally_bring_up`           | Contains launch files to start the manual and autonomous operating modes. |
| `sally_control`            | Implements obstacle avoidance and mobile base movement control.           |
| `sally_hardware_interface` | Handles communication between ROS 2 and the robot's hardware.             |
| `sally_msgs`               | Defines custom ROS 2 messages used for communication between nodes.       |
| `sally_sensors`            | Handles ultrasonic distance measurements.                                 |
| `sally_teleop`             | Implements manual teleoperation and servo head control.                   |

### ROS 2 communication 
The main topics currently used by the project include:

| Topic | Purpose |
|---|---|
| `/sally/dist` | Publishes ultrasonic distance measurements. |
| `/sally/rh_dist` | Provides additional distance information. |
| `/sally/decision` | Publishes obstacle avoidance decisions. |
| `/sally/servo_command` | Sends commands to the head servos. |
| `/sally/cmd_vel` | Sends linear and angular velocity commands to the mobile base. |

#### Custom Messages
- **ServoHead.msg:** Defines the head servo positions using two `float32` fields: `servo1` and `servo2`.
- **CarMovement.msg:** Defines mobile base movement commands using three fields: `rute` (route), `direction` (movement direction), and `speed` (movement speed).

## Installation and Dependencies

### **1. Environment setup**

Install Ubuntu 24.04 LTS and ROS 2 Jazzy.
Follow the official ROS 2 installation guide:

[ROS 2 Jazzy Installation Guide](https://docs.ros.org/en/jazzy/Installation.html)

### **2. Create the workspace**

``` bash 
mkdir -p ~/sally_ws/src
cd ~/sally_ws/src
```

### **3. Clone the repository**

```bash
git clone https://github.com/paoandreaa/PROJECT-SALLY-.git
```

### **4. Install dependencies**

SALLY includes a custom installation script to configure the Python hardware libraries and ROS 2 dependencies.


First, navigate to the workspace:

``` bash 
cd ~/sally_ws
```

Then, source the installation script:

``` bash 
source src/PROJECT-SALLY-/install_python_dependencies.sh
```

The script automatically:

- Loads the ROS 2 Jazzy environment.

- Installs Python hardware dependencies into an isolated .sally_deps directory.

- Installs ROS 2 system dependencies using rosdep.

- Configures the PYTHONPATH environment variable.

- Verifies the required PCA9685 and servo control libraries.

### **5. Build the workspace**

Compile the ROS 2 packages:

```bash 
colcon build
```

### **6. Source the workspace**

After building, source the workspace:

```bash
source install/setup.bash
```

For convenience, add the following command to your .bashrc file:

``` bash 
echo "source ~/sally_ws/install/setup.bash" >> ~/.bashrc
source ~/.bashrc
```

## Usage

SALLY supports two main operating modes:

### ⌨️ Manual Control 

The manual mode allows the operator to control the robot through ROS 2 nodes.

To launch:
```bash 
ros2 launch sally_bring_up sally_manual_control.launch.py
```

The head teleoperation node allows the operator to adjust the two servo positions.

### **Current keyboard controls:**

<p align="center">
  <img src="sally/public/img/keyboard_mapping.png" alt="Robot SALLY" width="500"/>
</p>



#### **Servo motor control**

The robot's head can be controlled using the following keyboard commands:

| Key   | Function           |
| ----- | ------------------ |
| A / D | Adjust servo 1     |
| W / S | Adjust servo 2     |
| Q     | Exit teleoperation |

#### **DC Motor Control (Wheels)**

The mobile base can be controlled using the arrow keys:

| Key             | Function                  |
|-----------------|---------------------------|
| ↑ (Up Arrow)    | Move forward               |
| ↓ (Down Arrow)  | Move backward              |
| ← (Left Arrow) | Turn left                  |
| → (Right Arrow)| Turn right                 |
| Spacebar        | Stop the robot             |
| Q               | Exit teleoperation         |

The initial servo positions are **90°** for both axes, with adjustments in **5°** increments.

### 🚙 Autonomous Control 

SALLY uses an ultrasonic sensor to measure the distance to nearby obstacles. The `obstacle_avoidance` node processes these measurements and determines the appropriate movement decision.

The current obstacle detection threshold is **15 cm**.

The obstacle avoidance process includes:

1. **Distance Measurement:** The ultrasonic sensor continuously measures the distance to obstacles.
2. **Obstacle Detection:** The system compares the measured distance against the 15 cm threshold.
3. **Movement Decision:** Based on the sensor readings, the system determines whether SALLY can move forward or needs to avoid an obstacle.
4. **Movement Control:** The `drive_controller` node receives movement commands and controls the mobile base.

This allows SALLY to navigate autonomously while responding to obstacles detected by its ultrasonic sensor.

To launch:

```bash 
ros2 launch sally_bring_up sally_automatic_control.launch.py
```

## Contributors
| Name          | GitHub Username |
|---------------|-----------------|
| Paola Andrea Dallos  | [@paoandreaa](https://github.com/paoandreaa) |
| Alvaro        | [@Bleyan](https://github.com/bleyan) |

## Thank You for Exploring SALLY! 🤖

![IEEE RAS Javeriana Footer](sally/public/img/footer.png)
