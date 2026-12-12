from abc import ABC, abstractmethod

# This is a good example of Interface Segregation Principle (ISP) adherence.
# HumanWorker implements both Workable and Eatable interfaces.
# RobotWorker implements only the Workable interface.
class Workable(ABC):
    @abstractmethod
    def work(self):
        pass

class Eatable(ABC):
    @abstractmethod
    def eat(self):
        pass

class HumanWorker(Workable, Eatable):
    def work(self):
        print("Human working")

    def eat(self):
        print("Human eating")

class RobotWorker(Workable):
    def work(self):
        print("Robot working")

human = HumanWorker()
robot = RobotWorker()
robot.work()
