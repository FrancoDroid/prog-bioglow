from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch, multitask
import setup as s

async def main():
    try:
        s.move.settings(straight_speed=800,straight_acceleration=600)
        await s.move.straight(250,Stop.BRAKE)
        await wait(10)
        await s.move.turn(45,Stop.BRAKE)
        await wait(10)
        await s.move.straight(340,Stop.BRAKE)
        await s.girar_pivo(s.motor_E,44,v_max=900, acel=700, desacel=800, kp=2.62, kd=2.5)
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
    await s.motor_D.run_time(-1000,4500,Stop.COAST)

async def fungo():
    await s.motor_C.run_time(1000,4500,Stop.HOLD)


async def abaixar_braço():
    await s.motor_C.run_angle(-600,220)

async def levantar_engrenagem():
    await wait(30)
    await s.motor_D.run_angle(1000, 1200, Stop.COAST)  