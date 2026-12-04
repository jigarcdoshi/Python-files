from abc import ABC, ABCMeta, abstractmethod


class FactoryClass(ABC):
  def orderProduct(self):
    self.product = self.createProduct()
    self.product.make()
    print(f"Price of product = {self.product.price}")

  @abstractmethod
  def createProduct(self): # factory method 
    pass 

class ProductAFactory(FactoryClass):
  def createProduct(self):
      return ProductA()


class ProductBFactory(FactoryClass):
  def createProduct(self):
      return ProductB()


class IProduct(metaclass=ABCMeta):
  @abstractmethod
  def make(self):
    pass

class ProductA(IProduct):
  def __init__(self):
    self.price = 100

  def make(self):
    print("This is how Product A is made")

class ProductB(IProduct):
  def __init__(self):
    self.price = 200
    
  def make(self):
    print("This is how Product B is made")
  
if __name__ == "__main__":
  factory_A = ProductAFactory() 
  factory_A.orderProduct()

  factory_B = ProductBFactory() 
  factory_B.orderProduct()
