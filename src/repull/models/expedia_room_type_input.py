from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.expedia_room_type_input_amenities import ExpediaRoomTypeInputAmenities
  from ..models.expedia_room_type_input_spaces_item import ExpediaRoomTypeInputSpacesItem





T = TypeVar("T", bound="ExpediaRoomTypeInput")



@_attrs_define
class ExpediaRoomTypeInput:
    """ 
        Attributes:
            units (int): How many identical units this room type sells. Each maps to one of your listings.
            max_occupancy (int):
            spaces (list[ExpediaRoomTypeInputSpacesItem]): Rooms and their beds.
            room_type_id (str | Unset): Update this room type; omit to create one.
            room_type (str | Unset): apartment, bungalow, cabin, chalet, condo, cottage, duplex, house, loft, penthouse,
                room, studio, studio_suite, suite, townhome, villa (and the hotel room types: single_room, double_room,
                twin_room, double_or_twin_room, triple_room, quadruple_room…). Default: 'condo'.
            bedrooms (int | Unset):  Default: 1.
            living_rooms (int | Unset):  Default: 0.
            base_rate (float | Unset): Nightly base rate in the property's currency. Once sync is on, the mapped listings'
                prices replace it night by night.
            amenities (ExpediaRoomTypeInputAmenities | Unset): Room amenities by Partner Central group (`bathroom-pco`,
                `kitchen-pco`, `climateControl-pco`, `roomView-pco`, …).
     """

    units: int
    max_occupancy: int
    spaces: list[ExpediaRoomTypeInputSpacesItem]
    room_type_id: str | Unset = UNSET
    room_type: str | Unset = 'condo'
    bedrooms: int | Unset = 1
    living_rooms: int | Unset = 0
    base_rate: float | Unset = UNSET
    amenities: ExpediaRoomTypeInputAmenities | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.expedia_room_type_input_amenities import ExpediaRoomTypeInputAmenities
        from ..models.expedia_room_type_input_spaces_item import ExpediaRoomTypeInputSpacesItem
        units = self.units

        max_occupancy = self.max_occupancy

        spaces = []
        for spaces_item_data in self.spaces:
            spaces_item = spaces_item_data.to_dict()
            spaces.append(spaces_item)



        room_type_id = self.room_type_id

        room_type = self.room_type

        bedrooms = self.bedrooms

        living_rooms = self.living_rooms

        base_rate = self.base_rate

        amenities: dict[str, Any] | Unset = UNSET
        if not isinstance(self.amenities, Unset):
            amenities = self.amenities.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "units": units,
            "maxOccupancy": max_occupancy,
            "spaces": spaces,
        })
        if room_type_id is not UNSET:
            field_dict["roomTypeId"] = room_type_id
        if room_type is not UNSET:
            field_dict["roomType"] = room_type
        if bedrooms is not UNSET:
            field_dict["bedrooms"] = bedrooms
        if living_rooms is not UNSET:
            field_dict["livingRooms"] = living_rooms
        if base_rate is not UNSET:
            field_dict["baseRate"] = base_rate
        if amenities is not UNSET:
            field_dict["amenities"] = amenities

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.expedia_room_type_input_amenities import ExpediaRoomTypeInputAmenities
        from ..models.expedia_room_type_input_spaces_item import ExpediaRoomTypeInputSpacesItem
        d = dict(src_dict)
        units = d.pop("units")

        max_occupancy = d.pop("maxOccupancy")

        spaces = []
        _spaces = d.pop("spaces")
        for spaces_item_data in (_spaces):
            spaces_item = ExpediaRoomTypeInputSpacesItem.from_dict(spaces_item_data)



            spaces.append(spaces_item)


        room_type_id = d.pop("roomTypeId", UNSET)

        room_type = d.pop("roomType", UNSET)

        bedrooms = d.pop("bedrooms", UNSET)

        living_rooms = d.pop("livingRooms", UNSET)

        base_rate = d.pop("baseRate", UNSET)

        _amenities = d.pop("amenities", UNSET)
        amenities: ExpediaRoomTypeInputAmenities | Unset
        if isinstance(_amenities,  Unset):
            amenities = UNSET
        else:
            amenities = ExpediaRoomTypeInputAmenities.from_dict(_amenities)




        expedia_room_type_input = cls(
            units=units,
            max_occupancy=max_occupancy,
            spaces=spaces,
            room_type_id=room_type_id,
            room_type=room_type,
            bedrooms=bedrooms,
            living_rooms=living_rooms,
            base_rate=base_rate,
            amenities=amenities,
        )


        expedia_room_type_input.additional_properties = d
        return expedia_room_type_input

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
