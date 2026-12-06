"""Mission 6&11 sequence.python --version


Stub mission grouped for menu option 6. Replace placeholder steps with
actual mission logic.
"""
from base_robot import PybricksBot
from pybricks.tools import wait

def run_mission_06_07_11():
    bot = PybricksBot()
    try:
        print("[Mission 06, 07, 11] Starting")
        bot.hub.speaker.beep()
    except Exception:
        pass


    # TODO: implement real sequence
    bot.move_left_arm(570, 502)
    bot.drive_forward(65, 250)  # Moving towards Humungus Fungus
    bot.move_left_arm(-175, 502)
    bot.drive_backward(8, 200)
    bot.drive_forward(2, 150)
    bot.move_left_arm(190, 502)
    bot.turn_right(35, 125)
    bot.drive_backward(4, 250)
    bot.move_left_arm(-500, 400)
    bot.turn_left(115, 125)
    bot.drive_forward(35, 200)
    bot.turn_left(45, 152)
    bot.drive_backward(15, 72)    
    bot.drive_forward(2, 150)
    bot.turn_left(93, 100)
    bot.drive_forward(35, 400)
    bot.turn_right(23, 102)
    bot.drive_forward(50, 500)
    # bot.turn_right(45, 150)
    # bot.drive_forward(30, 400)
    
    
    # bot.move_left_arm(570, 502)
    # bot.drive_forward(65, 267)
    # bot.move_left_arm(-400, 502)
    # bot.move_left_arm(350, 200)
    # bot.drive_backward(11, 100)
    # bot.move_left_arm(-550, 502)
    # bot.turn_left(60, 125)
    # bot.drive_forward(40, 200)
    # bot.turn_left(34, 152)
    # bot.drive_backward(16, 72)    
    # bot.drive_forward(2, 150)
    # bot.turn_left(92, 100)
    # bot.drive_forward(40,250)
    # bot.turn_right(25, 102)
    # bot.drive_forward(50,500)




    try:
        print("[Mission 06, 07, 11] Complete")
        bot.hub.speaker.beep(frequency=1000, duration=200)
    except Exception:
        pass

if __name__ == "__main__":
    run_mission_06_07_11()



