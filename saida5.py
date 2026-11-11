from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch, multitask
import setup as s

async def main():
    try:
        s.move.settings(straight_speed=800,straight_acceleration=400)
        await s.move.straight(250,Stop.BRAKE)
        await s.move.turn(45,Stop.BRAKE)
        await s.move.straight(370,Stop.BRAKE)
        await s.move.turn(45,Stop.BRAKE)
        await s.movesec(300,2500)
        await multitask(fungo(),formiga())
        await multitask(abaixar_braço(),levantar_engrenagem())
        s.move.settings(straight_speed=900,straight_acceleration=700)
        await s.move.straight(-207,Stop.BRAKE)
        await s.motor_E.run_angle(-700, 250,Stop.BRAKE)
        await s.move.straight(-620,Stop.BRAKE)

    except GeneratorExit:
        pass
    finally:

        s.move.stop()
        s.motor_C.stop()
        s.motor_D.stop()
        s.motor_E.stop()
        s.motor_F.stop()

async def formiga():
    await s.motor_D.run_time(-1000,4100,Stop.HOLD)

async def fungo():
    await s.motor_C.run_angle(1000,200,Stop.HOLD)


async def abaixar_braço():
    await s.motor_C.run_angle(-600,200)

async def levantar_engrenagem():
    await wait(25)
    await s.motor_D.run_angle(600, 700, Stop.COAST)  