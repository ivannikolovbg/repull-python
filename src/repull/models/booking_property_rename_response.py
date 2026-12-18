from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.booking_property_rename_response_previous import BookingPropertyRenameResponsePrevious





T = TypeVar("T", bound="BookingPropertyRenameResponse")



@_attrs_define
class BookingPropertyRenameResponse:
    """ 
        Attributes:
            hotel_id (str | Unset):  Example: 17319836.
            listing_id (str | Unset):  Example: 30084.
            name (str | Unset): The name Booking.com holds now, read back. Example: Maple Road Apartments.
            changed (bool | Unset): `false`: the property already had this name; nothing was sent.
            verified (bool | Unset): The name was read back from Booking.com after the change.
            stored (bool | Unset): Repull's stored copy of the property name was updated.
            previous (BookingPropertyRenameResponsePrevious | Unset):
     """

    hotel_id: str | Unset = UNSET
    listing_id: str | Unset = UNSET
    name: str | Unset = UNSET
    changed: bool | Unset = UNSET
    verified: bool | Unset = UNSET
    stored: bool | Unset = UNSET
    previous: BookingPropertyRenameResponsePrevious | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.booking_property_rename_response_previous import BookingPropertyRenameResponsePrevious
        hotel_id = self.hotel_id

        listing_id = self.listing_id

        name = self.name

        changed = self.changed

        verified = self.verified

        stored = self.stored

        previous: dict[str, Any] | Unset = UNSET
        if not isinstance(self.previous, Unset):
            previous = self.previous.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if hotel_id is not UNSET:
            field_dict["hotelId"] = hotel_id
        if listing_id is not UNSET:
            field_dict["listingId"] = listing_id
        if name is not UNSET:
            field_dict["name"] = name
        if changed is not UNSET:
            field_dict["changed"] = changed
        if verified is not UNSET:
            field_dict["verified"] = verified
        if stored is not UNSET:
            field_dict["stored"] = stored
        if previous is not UNSET:
            field_dict["previous"] = previous

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.booking_property_rename_response_previous import BookingPropertyRenameResponsePrevious
        d = dict(src_dict)
        hotel_id = d.pop("hotelId", UNSET)

        listing_id = d.pop("listingId", UNSET)

        name = d.pop("name", UNSET)

        changed = d.pop("changed", UNSET)

        verified = d.pop("verified", UNSET)

        stored = d.pop("stored", UNSET)

        _previous = d.pop("previous", UNSET)
        previous: BookingPropertyRenameResponsePrevious | Unset
        if isinstance(_previous,  Unset):
            previous = UNSET
        else:
            previous = BookingPropertyRenameResponsePrevious.from_dict(_previous)




        booking_property_rename_response = cls(
            hotel_id=hotel_id,
            listing_id=listing_id,
            name=name,
            changed=changed,
            verified=verified,
            stored=stored,
            previous=previous,
        )


        booking_property_rename_response.additional_properties = d
        return booking_property_rename_response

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
