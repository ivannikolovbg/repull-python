from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="BookingContentPolicyRatePlansItem")



@_attrs_define
class BookingContentPolicyRatePlansItem:
    """ 
        Attributes:
            rate_id (str | Unset): Booking.com rate plan id.
            name (None | str | Unset):
            room_ids (list[str] | Unset): Booking.com room ids the rate plan is sold on.
     """

    rate_id: str | Unset = UNSET
    name: None | str | Unset = UNSET
    room_ids: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        rate_id = self.rate_id

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        room_ids: list[str] | Unset = UNSET
        if not isinstance(self.room_ids, Unset):
            room_ids = self.room_ids




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if rate_id is not UNSET:
            field_dict["rateId"] = rate_id
        if name is not UNSET:
            field_dict["name"] = name
        if room_ids is not UNSET:
            field_dict["roomIds"] = room_ids

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        rate_id = d.pop("rateId", UNSET)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        room_ids = cast(list[str], d.pop("roomIds", UNSET))


        booking_content_policy_rate_plans_item = cls(
            rate_id=rate_id,
            name=name,
            room_ids=room_ids,
        )


        booking_content_policy_rate_plans_item.additional_properties = d
        return booking_content_policy_rate_plans_item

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
