from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch , multitask
import setup as s

async def main():
    try:
        s.move.settings(straight_speed=200,straight_acceleration=400)
        s.motor_C.run_angle(1000,1600,Stop.HOLD)
        await s.move.straight(400,Stop.BRAKE) 
        await s.movesec(200,1000)
        await s.motor_C.run_angle(-1000,1600,Stop.HOLD)
        await wait(500)
        s.move.straight(-450,Stop.BRAKE) 
        await wait(250)
        await s.motor_C.run_angle(1000,1600,Stop.HOLD)
        while Button.RIGHT not in s.hub.buttons.pressed():
            await wait(10) 
        s.move.settings(straight_speed=900,straight_acceleration=400)
        await s.move.straight(350,Stop.BRAKE) 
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
    await s.motor_C.run_angle(1000,1600,Stop.HOLD)

async def voltar():
    await s.move.straight(-450,Stop.BRAKE) 

async def abaixar2():
    await wait(250)
    await s.motor_C.run_angle(1000,1600,Stop.HOLD)

