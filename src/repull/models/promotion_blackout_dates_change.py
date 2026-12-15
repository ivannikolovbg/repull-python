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






T = TypeVar("T", bound="PromotionBlackoutDatesChange")



@_attrs_define
class PromotionBlackoutDatesChange:
    """ Airbnb top-rated guests and mobile-only discounts: blackout dates to add and remove, YYYY-MM-DD. Send alone. 30 per
    calendar year; from today, up to 2 years ahead.

        Attributes:
            add (list[datetime.date] | Unset):
            remove (list[datetime.date] | Unset):
     """

    add: list[datetime.date] | Unset = UNSET
    remove: list[datetime.date] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        add: list[str] | Unset = UNSET
        if not isinstance(self.add, Unset):
            add = []
            for add_item_data in self.add:
                add_item = add_item_data.isoformat()
                add.append(add_item)



        remove: list[str] | Unset = UNSET
        if not isinstance(self.remove, Unset):
            remove = []
            for remove_item_data in self.remove:
                remove_item = remove_item_data.isoformat()
                remove.append(remove_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if add is not UNSET:
            field_dict["add"] = add
        if remove is not UNSET:
            field_dict["remove"] = remove

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _add = d.pop("add", UNSET)
        add: list[datetime.date] | Unset = UNSET
        if _add is not UNSET:
            add = []
            for add_item_data in _add:
                add_item = isoparse(add_item_data).date()



                add.append(add_item)


        _remove = d.pop("remove", UNSET)
        remove: list[datetime.date] | Unset = UNSET
        if _remove is not UNSET:
            remove = []
            for remove_item_data in _remove:
                remove_item = isoparse(remove_item_data).date()



                remove.append(remove_item)


        promotion_blackout_dates_change = cls(
            add=add,
            remove=remove,
        )


        promotion_blackout_dates_change.additional_properties = d
        return promotion_blackout_dates_change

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
