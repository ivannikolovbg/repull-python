from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="UpdateAirbnbPropertyResponse200PropertyType0AttributesHouseRules")



@_attrs_define
class UpdateAirbnbPropertyResponse200PropertyType0AttributesHouseRules:
    """ 
        Attributes:
            allows_pets (bool | None | Unset):
            pet_capacity (int | None | Unset):
            allows_events (bool | None | Unset):
            allows_commercial_photography (bool | None | Unset):
            lock_up (bool | None | Unset):
     """

    allows_pets: bool | None | Unset = UNSET
    pet_capacity: int | None | Unset = UNSET
    allows_events: bool | None | Unset = UNSET
    allows_commercial_photography: bool | None | Unset = UNSET
    lock_up: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        allows_pets: bool | None | Unset
        if isinstance(self.allows_pets, Unset):
            allows_pets = UNSET
        else:
            allows_pets = self.allows_pets

        pet_capacity: int | None | Unset
        if isinstance(self.pet_capacity, Unset):
            pet_capacity = UNSET
        else:
            pet_capacity = self.pet_capacity

        allows_events: bool | None | Unset
        if isinstance(self.allows_events, Unset):
            allows_events = UNSET
        else:
            allows_events = self.allows_events

        allows_commercial_photography: bool | None | Unset
        if isinstance(self.allows_commercial_photography, Unset):
            allows_commercial_photography = UNSET
        else:
            allows_commercial_photography = self.allows_commercial_photography

        lock_up: bool | None | Unset
        if isinstance(self.lock_up, Unset):
            lock_up = UNSET
        else:
            lock_up = self.lock_up


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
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
        def _parse_allows_pets(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        allows_pets = _parse_allows_pets(d.pop("allowsPets", UNSET))


        def _parse_pet_capacity(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        pet_capacity = _parse_pet_capacity(d.pop("petCapacity", UNSET))


        def _parse_allows_events(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        allows_events = _parse_allows_events(d.pop("allowsEvents", UNSET))


        def _parse_allows_commercial_photography(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        allows_commercial_photography = _parse_allows_commercial_photography(d.pop("allowsCommercialPhotography", UNSET))


        def _parse_lock_up(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        lock_up = _parse_lock_up(d.pop("lockUp", UNSET))


        update_airbnb_property_response_200_property_type_0_attributes_house_rules = cls(
            allows_pets=allows_pets,
            pet_capacity=pet_capacity,
            allows_events=allows_events,
            allows_commercial_photography=allows_commercial_photography,
            lock_up=lock_up,
        )


        update_airbnb_property_response_200_property_type_0_attributes_house_rules.additional_properties = d
        return update_airbnb_property_response_200_property_type_0_attributes_house_rules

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
