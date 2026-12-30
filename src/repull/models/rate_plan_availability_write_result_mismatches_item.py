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






T = TypeVar("T", bound="RatePlanAvailabilityWriteResultMismatchesItem")



@_attrs_define
class RatePlanAvailabilityWriteResultMismatchesItem:
    """ 
        Attributes:
            date (datetime.date | Unset):
            field (str | Unset):
            sent (Any | Unset):
            got (Any | Unset):
     """

    date: datetime.date | Unset = UNSET
    field: str | Unset = UNSET
    sent: Any | Unset = UNSET
    got: Any | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        date: str | Unset = UNSET
        if not isinstance(self.date, Unset):
            date = self.date.isoformat()

        field = self.field

        sent = self.sent

        got = self.got


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if date is not UNSET:
            field_dict["date"] = date
        if field is not UNSET:
            field_dict["field"] = field
        if sent is not UNSET:
            field_dict["sent"] = sent
        if got is not UNSET:
            field_dict["got"] = got

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _date = d.pop("date", UNSET)
        date: datetime.date | Unset
        if isinstance(_date,  Unset):
            date = UNSET
        else:
            date = isoparse(_date).date()




        field = d.pop("field", UNSET)

        sent = d.pop("sent", UNSET)

        got = d.pop("got", UNSET)

        rate_plan_availability_write_result_mismatches_item = cls(
            date=date,
            field=field,
            sent=sent,
            got=got,
        )


        rate_plan_availability_write_result_mismatches_item.additional_properties = d
        return rate_plan_availability_write_result_mismatches_item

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
