from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="UpdateAirbnbPropertyBodyHouseRules")



@_attrs_define
class UpdateAirbnbPropertyBodyHouseRules:
    """ 
        Attributes:
            allows_pets (bool | Unset):
            pet_capacity (int | Unset):
            allows_events (bool | Unset):
            allows_commercial_photography (bool | Unset):
            lock_up (bool | Unset):
     """

    allows_pets: bool | Unset = UNSET
    pet_capacity: int | Unset = UNSET
    allows_events: bool | Unset = UNSET
    allows_commercial_photography: bool | Unset = UNSET
    lock_up: bool | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        allows_pets = self.allows_pets

        pet_capacity = self.pet_capacity

        allows_events = self.allows_events

        allows_commercial_photography = self.allows_commercial_photography

        lock_up = self.lock_up


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if allows_pets is not UNSET:
            field_dict["allowsPets"] = allows_pets
        if pet_capacity is not UNSET:
            field_dict["petCapacity"] = pet_capacity
        if allows_events is not UNSET:
            field_dict["allowsEvents"] = allows_events
        if allows_commercial_photography is not UNSET:
            field_dict["allowsCommercialPhotography"] = allows_commercial_photography
        if lock_up is not UNSET:
            field_dict["lockUp"] = lock_up

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        allows_pets = d.pop("allowsPets", UNSET)

        pet_capacity = d.pop("petCapacity", UNSET)

        allows_events = d.pop("allowsEvents", UNSET)

        allows_commercial_photography = d.pop("allowsCommercialPhotography", UNSET)

        lock_up = d.pop("lockUp", UNSET)

        update_airbnb_property_body_house_rules = cls(
            allows_pets=allows_pets,
            pet_capacity=pet_capacity,
            allows_events=allows_events,
            allows_commercial_photography=allows_commercial_photography,
            lock_up=lock_up,
        )

        return update_airbnb_property_body_house_rules

