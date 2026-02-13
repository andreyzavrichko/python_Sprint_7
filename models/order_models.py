from dataclasses import dataclass
from typing import List


@dataclass
class OrderRequest:
    firstName: str
    lastName: str
    address: str
    metroStation: int
    phone: str
    rentTime: int
    deliveryDate: str
    comment: str
    color: List[str]

    def to_dict(self):
        return {
            'firstName': self.firstName,
            'lastName': self.lastName,
            'address': self.address,
            'metroStation': self.metroStation,
            'phone': self.phone,
            'rentTime': self.rentTime,
            'deliveryDate': self.deliveryDate,
            'comment': self.comment,
            'color': self.color
        }
