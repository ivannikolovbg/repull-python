from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="BookingHostPhotoResponse")



@_attrs_define
class BookingHostPhotoResponse:
    """ 
        Attributes:
            listing_id (str | Unset):
            hotel_id (str | Unset):
            changed (list[str] | Unset):  Example: ['photo'].
            photo_url (None | str | Unset): Booking.com's copy of the photo; null after a removal.
     """

    listing_id: str | Unset = UNSET
    hotel_id: str | Unset = UNSET
    changed: list[str] | Unset = UNSET
    photo_url: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        listing_id = self.listing_id

        hotel_id = self.hotel_id

        changed: list[str] | Unset = UNSET
        if not isinstance(self.changed, Unset):
            changed = self.changed



        photo_url: None | str | Unset
        if isinstance(self.photo_url, Unset):
            photo_url = UNSET
        else:
            photo_url = self.photo_url


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if listing_id is not UNSET:
            field_dict["listingId"] = listing_id
        if hotel_id is not UNSET:
            field_dict["hotelId"] = hotel_id
        if changed is not UNSET:
            field_dict["changed"] = changed
        if photo_url is not UNSET:
            field_dict["photoUrl"] = photo_url

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        listing_id = d.pop("listingId", UNSET)

        hotel_id = d.pop("hotelId", UNSET)

        changed = cast(list[str], d.pop("changed", UNSET))


        def _parse_photo_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        photo_url = _parse_photo_url(d.pop("photoUrl", UNSET))


        booking_host_photo_response = cls(
            listing_id=listing_id,
            hotel_id=hotel_id,
            changed=changed,
            photo_url=photo_url,
        )


        booking_host_photo_response.additional_properties = d
        return booking_host_photo_response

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
