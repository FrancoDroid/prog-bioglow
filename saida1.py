from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop, Axis
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch, multitask, run_task
import setup as s

async def main():
    try:
        await s.motor_D.run_angle(600,150)
        s.move.settings(straight_speed=350,straight_acceleration=400)
        s.move.straight(832,Stop.BRAKE)
        await wait(1000)
        await s.motor_C.run_time(950,1000,Stop.HOLD)
        await wait(300)
        await s.motor_C.run_time(950,1600)
        await wait(100)
        s.move.settings(straight_speed=950)
        await s.move.straight(-735,Stop.BRAKE)
        s.motor_C.run_time(950,500)
        s.motor_D.run_angle(-600,150)
        await s.motor_E.run_angle(-800,300)
        




    except GeneratorExit:
        pass
    finally:
        s.move.stop()
        s.motor_C.stop()
        s.motor_D.stop()
        s.motor_E.stop()
        s.motor_F.stop()
