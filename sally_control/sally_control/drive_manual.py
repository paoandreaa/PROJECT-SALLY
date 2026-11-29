#!/usr/bin/env python3

import select
import sys
import termios
import time
import tty

import rclpy
from rclpy.node import Node
from sally_msgs.msg import CarMovement


class manual_driving(Node):

    def __init__(self):
        super().__init__("drive_manual")

        self.manual_directions = self.create_publisher(
            CarMovement,
            "/sally/cmd_vel",
            10
        )

        self.speed = 0.2
        self.last_key_time = 0.0
        self.key_timeout = 0.25  # Tiempo para volver a STOP si sueltas la tecla

        self.rute = "STOP"
        self.direction = "STRAIGHT"

        self.get_logger().info(
            "Manual driving started! "
            "Arrows: Move | Space: Stop | Q: Exit"
        )

        self.timer = self.create_timer(0.1, self.publish_command)

    def read_key(self):
        # Verifica si hay una tecla presionada sin bloquear el programa
        if select.select([sys.stdin], [], [], 0.05)[0]:
            key = sys.stdin.read(1)

            # Detectar secuencias de escape de las flechas (\x1b[A, \x1b[B, etc.)
            if key == "\x1b":
                if select.select([sys.stdin], [], [], 0.02)[0]:
                    key += sys.stdin.read(2)

            if key.lower() == "q" or key == "\x03":  # 'q' o Ctrl+C
                return False

            elif key == "\x1b[A":  # Flecha Arriba
                self.rute = "FORWARD"
                self.direction = "STRAIGHT"
                self.last_key_time = time.time()

            elif key == "\x1b[B":  # Flecha Abajo
                self.rute = "BACKWARD"
                self.direction = "STRAIGHT"
                self.last_key_time = time.time()

            elif key == "\x1b[C":  # Flecha Derecha
                self.direction = "RIGHT"
                self.last_key_time = time.time()

            elif key == "\x1b[D":  # Flecha Izquierda
                self.direction = "LEFT"
                self.last_key_time = time.time()

            elif key == " ":  # Barra espaciadora para frenar en seco
                self.rute = "STOP"
                self.direction = "STRAIGHT"

        return True

    def publish_command(self):
        # Si dejaste de presionar teclas por más de 0.25s, detiene el carro por seguridad
        if time.time() - self.last_key_time > self.key_timeout:
            self.rute = "STOP"
            self.direction = "STRAIGHT"

        velocity = CarMovement()
        velocity.rute = self.rute
        velocity.direction = self.direction
        velocity.speed = (
            self.speed
            if self.rute != "STOP" or self.direction != "STRAIGHT"
            else 0.0
        )

        self.manual_directions.publish(velocity)

        sys.stdout.write(
            f"\r\x1b[KRute: {velocity.rute:<8} | Direction: {velocity.direction:<8} | Speed: {velocity.speed:.1f}"
        )
        sys.stdout.flush()

    def destroy_node(self):
        velocity = CarMovement()
        velocity.rute = "STOP"
        velocity.direction = "STRAIGHT"
        velocity.speed = 0.0

        self.manual_directions.publish(velocity)
        super().destroy_node()


def main(args=None):
    rclpy.init(args=args)
    node = manual_driving()

    terminal = sys.stdin.fileno()
    original_settings = termios.tcgetattr(terminal)

    try:
        tty.setraw(terminal)

        while rclpy.ok():
            rclpy.spin_once(node, timeout_sec=0.01)
            if not node.read_key():
                break

    except KeyboardInterrupt:
        pass
    finally:
        termios.tcsetattr(terminal, termios.TCSADRAIN, original_settings)
        print("\n")
        node.get_logger().info("Manual driving finished.")
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
