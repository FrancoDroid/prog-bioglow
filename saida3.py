from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop, Axis
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch, multitask, run_task
import setup as s 

async def main():
    try:
        
        s.move.settings(straight_speed=600,straight_acceleration=600)
        await s.move.straight(215,Stop.BRAKE,)
        await s.move.turn(-45,Stop.BRAKE)
        await s.move.straight(380,Stop.BRAKE)
        await s.motor_E.run_angle(500,300,Stop.HOLD)
        await s.motor_F.run_angle(500,300,Stop.HOLD)
        await s.movesec(400,1300)
        await multitask(arvorizinha(),arvorizao())
        await wait(50)
        await s.motor_C.run_angle(1000,250,Stop.HOLD)
        await wait(50)
        await s.motor_C.run_angle(-1000,300,Stop.HOLD)
        await wait(50)
        await s.motor_C.run_angle(1000,250,Stop.HOLD)
        await s.move.straight(270,Stop.BRAKE)

      
    except GeneratorExit:
        pass
    finally:
        s.move.stop() 
        s.motor_E.stop()
        s.motor_F.stop()
        s.motor_C.stop()
        s.motor_D.stop()

async def arvorizinha():
    await s.motor_D.run_angle(-1000,350,Stop.BRAKE)

async def arvorizao():
    await s.motor_C.run_angle(-1000,1750,Stop.HOLD)