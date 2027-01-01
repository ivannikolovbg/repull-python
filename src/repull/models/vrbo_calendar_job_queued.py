from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.vrbo_calendar_job_queued_data import VrboCalendarJobQueuedData





T = TypeVar("T", bound="VrboCalendarJobQueued")



@_attrs_define
class VrboCalendarJobQueued:
    """ 
        Attributes:
            data (VrboCalendarJobQueuedData | Unset):
            vrbo_listing_number (str | Unset):
            warning (str | Unset): Present when some nights were not written, e.g. nights after the end of the calendar
                (today + 1,095 days) — the same `warning` the other answers of this write carry.
     """

    data: VrboCalendarJobQueuedData | Unset = UNSET
    vrbo_listing_number: str | Unset = UNSET
    warning: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.vrbo_calendar_job_queued_data import VrboCalendarJobQueuedData
        data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.data, Unset):
            data = self.data.to_dict()

        vrbo_listing_number = self.vrbo_listing_number

        warning = self.warning


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if data is not UNSET:
            field_dict["data"] = data
        if vrbo_listing_number is not UNSET:
            field_dict["vrboListingNumber"] = vrbo_listing_number
        if warning is not UNSET:
            field_dict["warning"] = warning

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.vrbo_calendar_job_queued_data import VrboCalendarJobQueuedData
        d = dict(src_dict)
        _data = d.pop("data", UNSET)
        data: VrboCalendarJobQueuedData | Unset
        if isinstance(_data,  Unset):
            data = UNSET
        else:
            data = VrboCalendarJobQueuedData.from_dict(_data)




        vrbo_listing_number = d.pop("vrboListingNumber", UNSET)

        warning = d.pop("warning", UNSET)

        vrbo_calendar_job_queued = cls(
            data=data,
            vrbo_listing_number=vrbo_listing_number,
            warning=warning,
        )


        vrbo_calendar_job_queued.additional_properties = d
        return vrbo_calendar_job_queued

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
