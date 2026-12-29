from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="UpdateAirbnbBookingSettingsResponse200DataSettingsGuestControls")



@_attrs_define
class UpdateAirbnbBookingSettingsResponse200DataSettingsGuestControls:
    """ Airbnb's guest controls. Write them with `guestControls` on `PUT …/booking-settings`. `null` for a switch Airbnb has
    not reported.

        Attributes:
            allows_children (bool | None | Unset):
            allows_infants (bool | None | Unset):
            allows_pets (bool | None | Unset):
            allows_smoking (bool | None | Unset):
            allows_events (bool | None | Unset):
     """

    allows_children: bool | None | Unset = UNSET
    allows_infants: bool | None | Unset = UNSET
    allows_pets: bool | None | Unset = UNSET
    allows_smoking: bool | None | Unset = UNSET
    allows_events: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        allows_children: bool | None | Unset
        if isinstance(self.allows_children, Unset):
            allows_children = UNSET
        else:
            allows_children = self.allows_children

        allows_infants: bool | None | Unset
        if isinstance(self.allows_infants, Unset):
            allows_infants = UNSET
        else:
            allows_infants = self.allows_infants

        allows_pets: bool | None | Unset
        if isinstance(self.allows_pets, Unset):
            allows_pets = UNSET
        else:
            allows_pets = self.allows_pets

        allows_smoking: bool | None | Unset
        if isinstance(self.allows_smoking, Unset):
            allows_smoking = UNSET
        else:
            allows_smoking = self.allows_smoking

        allows_events: bool | None | Unset
        if isinstance(self.allows_events, Unset):
            allows_events = UNSET
        else:
            allows_events = self.allows_events


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if allows_children is not UNSET:
            field_dict["allowsChildren"] = allows_children
        if allows_infants is not UNSET:
            field_dict["allowsInfants"] = allows_infants
        if allows_pets is not UNSET:
            field_dict["allowsPets"] = allows_pets
        if allows_smoking is not UNSET:
            field_dict["allowsSmoking"] = allows_smoking
        if allows_events is not UNSET:
            field_dict["allowsEvents"] = allows_events

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_allows_children(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        allows_children = _parse_allows_children(d.pop("allowsChildren", UNSET))


        def _parse_allows_infants(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        allows_infants = _parse_allows_infants(d.pop("allowsInfants", UNSET))


        def _parse_allows_pets(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        allows_pets = _parse_allows_pets(d.pop("allowsPets", UNSET))


        def _parse_allows_smoking(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        allows_smoking = _parse_allows_smoking(d.pop("allowsSmoking", UNSET))


        def _parse_allows_events(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        allows_events = _parse_allows_events(d.pop("allowsEvents", UNSET))


        update_airbnb_booking_settings_response_200_data_settings_guest_controls = cls(
            allows_children=allows_children,
            allows_infants=allows_infants,
            allows_pets=allows_pets,
            allows_smoking=allows_smoking,
            allows_events=allows_events,
        )


        update_airbnb_booking_settings_response_200_data_settings_guest_controls.additional_properties = d
        return update_airbnb_booking_settings_response_200_data_settings_guest_controls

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
