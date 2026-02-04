radio.onReceivedNumber(function (receivedNumber) {
    got = receivedNumber
    if (got == 1) {
        Kitronik_Move_Motor.move(Kitronik_Move_Motor.DriveDirections.Forward, 52)
    } else {
        if (got == 2) {
            Kitronik_Move_Motor.stop()
        } else {
            if (got == 3) {
                Kitronik_Move_Motor.spin(Kitronik_Move_Motor.SpinDirections.Left, 15)
            } else {
                if (got == 4) {
                    Kitronik_Move_Motor.spin(Kitronik_Move_Motor.SpinDirections.Right, 15)
                } else {
                    Kitronik_Move_Motor.stop()
                }
            }
        }
    }
})
let dialka = 0
let got = 0
radio.setGroup(126)
got = 0
Kitronik_Move_Motor.turnRadius(Kitronik_Move_Motor.TurnRadii.Tight)
basic.showLeds(`
    . . . . .
    . . # . .
    . # # # .
    . . # . .
    . . . . .
    `)
basic.forever(function () {
    Kitronik_Move_Motor.setUltrasonicUnits(Kitronik_Move_Motor.Units.Centimeters)
    basic.showNumber(Kitronik_Move_Motor.measure())
    dialka = Kitronik_Move_Motor.measure()
    if (Kitronik_Move_Motor.measure() < 6) {
        Kitronik_Move_Motor.stop()
    }
})
