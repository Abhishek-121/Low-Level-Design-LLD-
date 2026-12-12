from abc import ABC, abstractmethod

# This is a bad example of Interface Segregation Principle (ISP) violation.
# RobotWorker should not be forced to implement the eat method, but it inherits from Worker
# which requires an eat method, leading to a potential runtime exception.
class Worker(ABC):
    @abstractmethod
    def work(self):
        pass

    @abstractmethod
    def eat(self):
        pass

class HumanWorker(Worker):
    def work(self):
        print("Human working")

    def eat(self):
        print("Human eating")

class RobotWorker(Worker):
    def work(self):
        print("Robot working")

    def eat(self):
        raise Exception("Robot does not eat")

robot = RobotWorker()
robot.work()
# robot.eat()  # This will raise an exception.
