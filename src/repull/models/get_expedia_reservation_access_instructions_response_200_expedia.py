from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="GetExpediaReservationAccessInstructionsResponse200Expedia")



@_attrs_define
class GetExpediaReservationAccessInstructionsResponse200Expedia:
    """ The Expedia property and room type the listing is a unit of.

        Attributes:
            listing_id (str | Unset):
            property_id (str | Unset):
            room_type_id (str | Unset):
            connection_id (None | str | Unset):
     """

    listing_id: str | Unset = UNSET
    property_id: str | Unset = UNSET
    room_type_id: str | Unset = UNSET
    connection_id: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        listing_id = self.listing_id

        property_id = self.property_id

        room_type_id = self.room_type_id

        connection_id: None | str | Unset
        if isinstance(self.connection_id, Unset):
            connection_id = UNSET
        else:
            connection_id = self.connection_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if listing_id is not UNSET:
            field_dict["listingId"] = listing_id
        if property_id is not UNSET:
            field_dict["propertyId"] = property_id
        if room_type_id is not UNSET:
            field_dict["roomTypeId"] = room_type_id
        if connection_id is not UNSET:
            field_dict["connectionId"] = connection_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        listing_id = d.pop("listingId", UNSET)

        property_id = d.pop("propertyId", UNSET)

        room_type_id = d.pop("roomTypeId", UNSET)

        def _parse_connection_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        connection_id = _parse_connection_id(d.pop("connectionId", UNSET))


        get_expedia_reservation_access_instructions_response_200_expedia = cls(
            listing_id=listing_id,
            property_id=property_id,
            room_type_id=room_type_id,
            connection_id=connection_id,
        )


        get_expedia_reservation_access_instructions_response_200_expedia.additional_properties = d
        return get_expedia_reservation_access_instructions_response_200_expedia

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
