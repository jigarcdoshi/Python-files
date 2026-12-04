from dataclasses import dataclass, field
from enum import Enum
from decimal import Decimal

class SpotType(Enum): 
    REGULAR = "REGULAR"
    COMPACT = "COMPACT"
    LARGE = "LARGE"

class CarType(Enum):
    CAR = "CAR"
    BIKE = "BIKE"
    TRUCK = "TRUCK"

class ParkingError(Exception):
    pass

@dataclass
class ParkingSpot: 
    spot_id:str
    spot_type: SpotType
    spot_floor: int
    parked_vehicle: Vehicle| None = field(default=None, init=False)

    @property
    def is_available(self):
        return self.parked_vehicle is None

    def can_fit(self, vehicle:Vehicle):
        if not self.is_available:
            return False
        
        return ( (self.spot_type == SpotType.REGULAR and vehicle.type == CarType.CAR) 
           or (self.spot_type == SpotType.COMPACT and vehicle.type == CarType.BIKE)
           or ( self.spot_type == SpotType.LARGE  and vehicle.type == CarType.TRUCK) )

    def park(self, vehicle:Vehicle):
        if not self.is_available:
            raise ParkingError("Spot Not available")
        if not self.can_fit(vehicle): 
            raise ParkingError("cannot fit Vehicle")
        
        self.parked_vehicle = vehicle 



@dataclass
class Vehicle: 
    license:str
    type: CarType


@dataclass
class ParkingLot:
    name:str
    floors: list[ParkingFloor]

    @property
    def is_garage_full(self): 
        return all(floor.is_floor_full for floor in self.floors )

    def assign_parking_spot(self, vehicle:Vehicle)->ParkingSpot:
        for floor in self.floors: 
            if floor.is_floor_full:
                continue
            for spot in floor.spots:
                if spot.is_available and spot.can_fit(vehicle):
                    try: 
                        spot.park(vehicle)
                        if spot.parked_vehicle == vehicle:
                            return spot
                    except ParkingError as p:
                        continue 

        

@dataclass
class ParkingFloor:
    floor_num:int 
    spots: list[ParkingSpot]

    @property
    def is_floor_full(self): 
        return all(not spot.is_available for spot in self.spots)


def main(): 
    spotsF1 = [
        ParkingSpot(spot_id="F1-S1", spot_type=SpotType.REGULAR, spot_floor=1),
        ParkingSpot(spot_id="F1-S2", spot_type=SpotType.REGULAR, spot_floor=1),
        ParkingSpot(spot_id="F1-S3", spot_type=SpotType.REGULAR, spot_floor=1)
    ]
    spotsF2 = [
        ParkingSpot(spot_id="F2-S1", spot_type=SpotType.REGULAR, spot_floor=2),
        ParkingSpot(spot_id="F2-S2", spot_type=SpotType.COMPACT, spot_floor=2),
        ParkingSpot(spot_id="F2-S3", spot_type=SpotType.LARGE, spot_floor=2)
    ]
    floor1 = ParkingFloor(1, spotsF1)
    floor2 = ParkingFloor(2, spotsF2)

    parking_garage = ParkingLot("Edison parking", [floor1, floor2])
    v1 = Vehicle("MyCar123", type=CarType.CAR)
    v2 = Vehicle("MyTruck123", type=CarType.TRUCK)
    v3 = Vehicle("MyBike123", type =CarType.BIKE)

    spot1:ParkingSpot = parking_garage.assign_parking_spot(v1)
    print(f"{v1.license} is parked at {spot1.spot_id}")

    spot2:ParkingSpot = parking_garage.assign_parking_spot(v2)
    print(f"{v2.license} is parked at {spot2.spot_id}")

    spot3:ParkingSpot = parking_garage.assign_parking_spot(v3)
    print(f"{v3.license} is parked at {spot3.spot_id}")
        

if __name__ == "__main__": 
    main()
   