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






T = TypeVar("T", bound="RatePlanAvailabilityWriteResultRangesItem")



@_attrs_define
class RatePlanAvailabilityWriteResultRangesItem:
    """ 
        Attributes:
            start (datetime.date | Unset):
            end (datetime.date | Unset):
            ok (bool | Unset):
            error (str | Unset):
     """

    start: datetime.date | Unset = UNSET
    end: datetime.date | Unset = UNSET
    ok: bool | Unset = UNSET
    error: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        start: str | Unset = UNSET
        if not isinstance(self.start, Unset):
            start = self.start.isoformat()

        end: str | Unset = UNSET
        if not isinstance(self.end, Unset):
            end = self.end.isoformat()

        ok = self.ok

        error = self.error


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if start is not UNSET:
            field_dict["start"] = start
        if end is not UNSET:
            field_dict["end"] = end
        if ok is not UNSET:
            field_dict["ok"] = ok
        if error is not UNSET:
            field_dict["error"] = error

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _start = d.pop("start", UNSET)
        start: datetime.date | Unset
        if isinstance(_start,  Unset):
            start = UNSET
        else:
            start = isoparse(_start).date()




        _end = d.pop("end", UNSET)
        end: datetime.date | Unset
        if isinstance(_end,  Unset):
            end = UNSET
        else:
            end = isoparse(_end).date()




        ok = d.pop("ok", UNSET)

        error = d.pop("error", UNSET)

        rate_plan_availability_write_result_ranges_item = cls(
            start=start,
            end=end,
            ok=ok,
            error=error,
        )


        rate_plan_availability_write_result_ranges_item.additional_properties = d
        return rate_plan_availability_write_result_ranges_item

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
