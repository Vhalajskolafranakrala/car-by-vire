def on_received_number(receivedNumber):
    global got
    got = receivedNumber
    if got == 1:
        Kitronik_Move_Motor.move(Kitronik_Move_Motor.DriveDirections.FORWARD, 52)
    else:
        if got == 2:
            Kitronik_Move_Motor.stop()
        else:
            if got == 3:
                Kitronik_Move_Motor.spin(Kitronik_Move_Motor.SpinDirections.LEFT, 15)
            else:
                if got == 4:
                    Kitronik_Move_Motor.spin(Kitronik_Move_Motor.SpinDirections.RIGHT, 15)
                else:
                    Kitronik_Move_Motor.stop()
radio.on_received_number(on_received_number)

dialka = 0
got = 0
radio.set_group(126)
got = 0
Kitronik_Move_Motor.turn_radius(Kitronik_Move_Motor.TurnRadii.TIGHT)
basic.show_leds("""
    . . . . .
    . . # . .
    . # # # .
    . . # . .
    . . . . .
    """)

def on_forever():
    global dialka
    Kitronik_Move_Motor.set_ultrasonic_units(Kitronik_Move_Motor.Units.CENTIMETERS)
    basic.show_number(Kitronik_Move_Motor.measure())
    dialka = Kitronik_Move_Motor.measure()
    if Kitronik_Move_Motor.measure() < 6:
        Kitronik_Move_Motor.stop()
basic.forever(on_forever)
