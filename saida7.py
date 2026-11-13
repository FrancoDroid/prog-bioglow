from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch , multitask
import setup as s

async def main():
    try:
        s.move.settings(straight_speed=400,straight_acceleration=400)
        s.motor_C.run_angle(1000,1300,Stop.COAST)
        await s.move.straight(400,Stop.BRAKE) 
        await s.movesec(200,1000)
        await s.motor_C.run_angle(-1000,1300,Stop.HOLD)
        await wait(80)
        s.move.straight(-450,Stop.BRAKE) 
        await wait(350)
        await s.motor_C.run_angle(1000,1600,Stop.HOLD)
    except GeneratorExit:
        pass
    finally:
        s.move.stop()
        s.motor_C.stop()
        s.motor_D.stop()
        s.motor_E.stop()
        s.motor_F.stop()


async def andar():
    await s.move.straight(500,Stop.BRAKE) 

async def abaixar():
    await s.motor_C.run_angle(1000,1500,Stop.HOLD)

async def voltar():
    await s.move.straight(-450,Stop.BRAKE) 

async def abaixar2():
    await wait(290)
    await s.motor_C.run_angle(1000,1500,Stop.HOLD)

