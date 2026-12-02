from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime






T = TypeVar("T", bound="GroupHoldUnitsItem")



@_attrs_define
class GroupHoldUnitsItem:
    """ 
        Attributes:
            listing_id (None | str | Unset):  Example: 30908.
            date (datetime.date | Unset):
            held (int | Unset):  Example: 5.
            booked (int | None | Unset):  Example: 1.
     """

    listing_id: None | str | Unset = UNSET
    date: datetime.date | Unset = UNSET
    held: int | Unset = UNSET
    booked: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        listing_id: None | str | Unset
        if isinstance(self.listing_id, Unset):
            listing_id = UNSET
        else:
            listing_id = self.listing_id

        date: str | Unset = UNSET
        if not isinstance(self.date, Unset):
            date = self.date.isoformat()

        held = self.held

        booked: int | None | Unset
        if isinstance(self.booked, Unset):
            booked = UNSET
        else:
            booked = self.booked


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if listing_id is not UNSET:
            field_dict["listingId"] = listing_id
        if date is not UNSET:
            field_dict["date"] = date
        if held is not UNSET:
            field_dict["held"] = held
        if booked is not UNSET:
            field_dict["booked"] = booked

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


        _date = d.pop("date", UNSET)
        date: datetime.date | Unset
        if isinstance(_date,  Unset):
            date = UNSET
        else:
            date = isoparse(_date).date()




        held = d.pop("held", UNSET)

        def _parse_booked(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        booked = _parse_booked(d.pop("booked", UNSET))


        group_hold_units_item = cls(
            listing_id=listing_id,
            date=date,
            held=held,
            booked=booked,
        )


        group_hold_units_item.additional_properties = d
        return group_hold_units_item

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
