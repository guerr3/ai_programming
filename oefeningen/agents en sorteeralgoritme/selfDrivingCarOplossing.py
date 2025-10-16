class Percept:
    pass

class LidarSensorInput(Percept):
    def __init__(self):
        self.DistanceTo = 0.0

class Actuator:
    def __str__(self):
        pass

class Brake(Actuator):
    def __str__(self):
        return "BRAKE"

class Nothing(Actuator):
    def __str__(self):
        return "NOTHING"

class Agent:
    def process(self, p):
        pass

class SelfDrivingCar(Agent):
    def __init__(self):
        self.currentTimestamp = 0
        self.prevDistance = 0.0
        self.prevDistanceTimestamp = 0
        self.hasState = False

    def process(self, p):
        self.currentTimestamp += 1
        action = Nothing()

        if isinstance(p, LidarSensorInput):
            lidarPerception = p
            currDistance = lidarPerception.DistanceTo

            if self.hasState:
                if currDistance < self.prevDistance:
                    relativeVelocity = (self.prevDistance - currDistance) / (self.currentTimestamp - self.prevDistanceTimestamp)
                    timeUntilCollision = currDistance / relativeVelocity

                    if timeUntilCollision < 5:
                        action = Brake()

            self.prevDistanceTimestamp = self.currentTimestamp
            self.prevDistance = currDistance
            self.hasState = True

        return action

if __name__ == "__main__":
    sensor = LidarSensorInput()
    agent = SelfDrivingCar()

    sensor.DistanceTo = 10
    action = agent.process(sensor)
    print(action)

    sensor.DistanceTo = 15
    action = agent.process(sensor)
    print(action)

    sensor.DistanceTo = 13
    action = agent.process(sensor)
    print(action)

    sensor.DistanceTo = 10
    action = agent.process(sensor)
    print(action)