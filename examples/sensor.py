sensornode.start(1)
sonar_distance = 0
pins.set_pull(DigitalPin.P1, PinPullMode.PULL_NONE)
datalogger.set_column_titles("timestamp", "Sonar", "PIR")

def on_forever():
    global sonar_distance
    sonar_distance = sonarbit.sonarbit_distance(Distance_Unit.DISTANCE_UNIT_MM, DigitalPin.P0)
    datalogger.log(datalogger.create_cv("timestamp", clock.date() + " " + clock.time()),
        datalogger.create_cv("Sonar", sonar_distance),
        datalogger.create_cv("PIR", pins.digital_read_pin(DigitalPin.P1)))
    basic.pause(1000)
basic.forever(on_forever)
