from abc import ABCMeta, ABC, abstractmethod


# Invoker  - > House 
class Room():
  def __init__(self, light):
    self._light = light
    self._command = {}

  pass

# Receiver  -> Lights 

class Lights():
  def switchON():
    print("The Light is ON")
    pass
  def switchOFF():
    print("The Light is OFF")
    pass 

  
# Icommand 
class ICommand(metaclass=ABCMeta):
  @abstractmethod
  def execute(self):
    raise NotImplementedError


class SwitchONCommand(ICommand):
  def __init__(self, light:Lights):
    self._light = light

  def execute(self):
    self._light.switchON()
    print("Switch Light ON execute\n")    
    pass


class SwitchOFFCommand(ICommand):
  def __init__(self, light:Lights):
    self._light = light

  def execute(self):
    self._light.switchOFF()
    print("Switch Light OFF execute\n")
    pass


# commands  implements Icommand interface  -> switchON 

# client -> Main 
if __name__ == "__main__":


