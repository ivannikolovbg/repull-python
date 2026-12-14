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






T = TypeVar("T", bound="ListingActiveResponseMultiUnitRecount")



@_attrs_define
class ListingActiveResponseMultiUnitRecount:
    """ 
        Attributes:
            from_ (datetime.date | Unset):
            to (datetime.date | Unset):
            nights (int | Unset): Nights recounted.
            changed_nights (int | Unset): Nights whose units changed.
            pushed (bool | Unset): Every channel accepted the push.
     """

    from_: datetime.date | Unset = UNSET
    to: datetime.date | Unset = UNSET
    nights: int | Unset = UNSET
    changed_nights: int | Unset = UNSET
    pushed: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from_: str | Unset = UNSET
        if not isinstance(self.from_, Unset):
            from_ = self.from_.isoformat()

        to: str | Unset = UNSET
        if not isinstance(self.to, Unset):
            to = self.to.isoformat()

        nights = self.nights

        changed_nights = self.changed_nights

        pushed = self.pushed


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if from_ is not UNSET:
            field_dict["from"] = from_
        if to is not UNSET:
            field_dict["to"] = to
        if nights is not UNSET:
            field_dict["nights"] = nights
        if changed_nights is not UNSET:
            field_dict["changedNights"] = changed_nights
        if pushed is not UNSET:
            field_dict["pushed"] = pushed

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _from_ = d.pop("from", UNSET)
        from_: datetime.date | Unset
        if isinstance(_from_,  Unset):
            from_ = UNSET
        else:
            from_ = isoparse(_from_).date()




        _to = d.pop("to", UNSET)
        to: datetime.date | Unset
        if isinstance(_to,  Unset):
            to = UNSET
        else:
            to = isoparse(_to).date()




        nights = d.pop("nights", UNSET)

        changed_nights = d.pop("changedNights", UNSET)

        pushed = d.pop("pushed", UNSET)

        listing_active_response_multi_unit_recount = cls(
            from_=from_,
            to=to,
            nights=nights,
            changed_nights=changed_nights,
            pushed=pushed,
        )


        listing_active_response_multi_unit_recount.additional_properties = d
        return listing_active_response_multi_unit_recount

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
