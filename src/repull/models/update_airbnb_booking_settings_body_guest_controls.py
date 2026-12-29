from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="UpdateAirbnbBookingSettingsBodyGuestControls")



@_attrs_define
class UpdateAirbnbBookingSettingsBodyGuestControls:
    """ Airbnb's guest controls: whether the place suits children and infants, and allows pets, smoking and events. Send any
    of them; the ones you leave out keep their value (Airbnb needs all five on a write, so Repull reads the rest first).
    A no to children or infants needs `childrenNotAllowedDetails`, or Airbnb refuses it. For a listing grouped into an
    Airbnb property, pets and events belong to the property: set them with `PUT /v1/channels/airbnb/properties/{id}`
    (`houseRules`); sending them here is a `422`.

        Attributes:
            allows_children (bool | None | Unset):
            allows_infants (bool | None | Unset):
            allows_pets (bool | None | Unset):  Example: True.
            allows_smoking (bool | None | Unset):
            allows_events (bool | None | Unset):
            children_not_allowed_details (None | str | Unset): Why the place is not suitable for children. Sent to Airbnb
                only with a no to children or infants. Example: Pool without a fence.
     """

    allows_children: bool | None | Unset = UNSET
    allows_infants: bool | None | Unset = UNSET
    allows_pets: bool | None | Unset = UNSET
    allows_smoking: bool | None | Unset = UNSET
    allows_events: bool | None | Unset = UNSET
    children_not_allowed_details: None | str | Unset = UNSET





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

        children_not_allowed_details: None | str | Unset
        if isinstance(self.children_not_allowed_details, Unset):
            children_not_allowed_details = UNSET
        else:
            children_not_allowed_details = self.children_not_allowed_details


        field_dict: dict[str, Any] = {}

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
        if children_not_allowed_details is not UNSET:
            field_dict["childrenNotAllowedDetails"] = children_not_allowed_details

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


        def _parse_children_not_allowed_details(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        children_not_allowed_details = _parse_children_not_allowed_details(d.pop("childrenNotAllowedDetails", UNSET))


        update_airbnb_booking_settings_body_guest_controls = cls(
            allows_children=allows_children,
            allows_infants=allows_infants,
            allows_pets=allows_pets,
            allows_smoking=allows_smoking,
            allows_events=allows_events,
            children_not_allowed_details=children_not_allowed_details,
        )

        return update_airbnb_booking_settings_body_guest_controls

