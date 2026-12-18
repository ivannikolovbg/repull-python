from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="RatePlanPricingTypeChangeRoomsItem")



@_attrs_define
class RatePlanPricingTypeChangeRoomsItem:
    """ 
        Attributes:
            listing_id (None | str | Unset):
            room_id (str | Unset):
            from_ (None | str | Unset):
            to (str | Unset):
            changed (bool | Unset):
     """

    listing_id: None | str | Unset = UNSET
    room_id: str | Unset = UNSET
    from_: None | str | Unset = UNSET
    to: str | Unset = UNSET
    changed: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        listing_id: None | str | Unset
        if isinstance(self.listing_id, Unset):
            listing_id = UNSET
        else:
            listing_id = self.listing_id

        room_id = self.room_id

        from_: None | str | Unset
        if isinstance(self.from_, Unset):
            from_ = UNSET
        else:
            from_ = self.from_

        to = self.to

        changed = self.changed


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if listing_id is not UNSET:
            field_dict["listingId"] = listing_id
        if room_id is not UNSET:
            field_dict["roomId"] = room_id
        if from_ is not UNSET:
            field_dict["from"] = from_
        if to is not UNSET:
            field_dict["to"] = to
        if changed is not UNSET:
            field_dict["changed"] = changed

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_listing_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        listing_id = _parse_listing_id(d.pop("listingId", UNSET))


        room_id = d.pop("roomId", UNSET)

        def _parse_from_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        from_ = _parse_from_(d.pop("from", UNSET))


        to = d.pop("to", UNSET)

        changed = d.pop("changed", UNSET)

        rate_plan_pricing_type_change_rooms_item = cls(
            listing_id=listing_id,
            room_id=room_id,
            from_=from_,
            to=to,
            changed=changed,
        )


        rate_plan_pricing_type_change_rooms_item.additional_properties = d
        return rate_plan_pricing_type_change_rooms_item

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
