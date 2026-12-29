from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.report_guest_misconduct_response_202_status import ReportGuestMisconductResponse202Status
from ..types import UNSET, Unset






T = TypeVar("T", bound="ReportGuestMisconductResponse202")



@_attrs_define
class ReportGuestMisconductResponse202:
    """ 
        Attributes:
            status (ReportGuestMisconductResponse202Status | Unset):
            job_id (str | Unset):
            poll (str | Unset):  Example: /v1/channels/expedia/jobs/9c2f….
            message (str | Unset):
     """

    status: ReportGuestMisconductResponse202Status | Unset = UNSET
    job_id: str | Unset = UNSET
    poll: str | Unset = UNSET
    message: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value


        job_id = self.job_id

        poll = self.poll

        message = self.message


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if status is not UNSET:
            field_dict["status"] = status
        if job_id is not UNSET:
            field_dict["jobId"] = job_id
        if poll is not UNSET:
            field_dict["poll"] = poll
        if message is not UNSET:
            field_dict["message"] = message

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _status = d.pop("status", UNSET)
        status: ReportGuestMisconductResponse202Status | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = ReportGuestMisconductResponse202Status(_status)




        job_id = d.pop("jobId", UNSET)

        poll = d.pop("poll", UNSET)

        message = d.pop("message", UNSET)

        report_guest_misconduct_response_202 = cls(
            status=status,
            job_id=job_id,
            poll=poll,
            message=message,
        )


        report_guest_misconduct_response_202.additional_properties = d
        return report_guest_misconduct_response_202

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
