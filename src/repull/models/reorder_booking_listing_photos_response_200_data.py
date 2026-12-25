from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ReorderBookingListingPhotosResponse200Data")



@_attrs_define
class ReorderBookingListingPhotosResponse200Data:
    """ 
        Attributes:
            order (list[str] | Unset): The gallery order as Booking.com now holds it.
            changed (bool | Unset):
            smart_ordering (bool | Unset):
            room_id (str | Unset):
     """

    order: list[str] | Unset = UNSET
    changed: bool | Unset = UNSET
    smart_ordering: bool | Unset = UNSET
    room_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        order: list[str] | Unset = UNSET
        if not isinstance(self.order, Unset):
            order = self.order



        changed = self.changed

        smart_ordering = self.smart_ordering

        room_id = self.room_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if order is not UNSET:
            field_dict["order"] = order
        if changed is not UNSET:
            field_dict["changed"] = changed
        if smart_ordering is not UNSET:
            field_dict["smartOrdering"] = smart_ordering
        if room_id is not UNSET:
            field_dict["roomId"] = room_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        order = cast(list[str], d.pop("order", UNSET))


        changed = d.pop("changed", UNSET)

        smart_ordering = d.pop("smartOrdering", UNSET)

        room_id = d.pop("roomId", UNSET)

        reorder_booking_listing_photos_response_200_data = cls(
            order=order,
            changed=changed,
            smart_ordering=smart_ordering,
            room_id=room_id,
        )


        reorder_booking_listing_photos_response_200_data.additional_properties = d
        return reorder_booking_listing_photos_response_200_data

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
