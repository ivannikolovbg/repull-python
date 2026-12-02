from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.get_expedia_reservation_access_instructions_response_202_status import GetExpediaReservationAccessInstructionsResponse202Status
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.get_expedia_reservation_access_instructions_response_202_expedia import GetExpediaReservationAccessInstructionsResponse202Expedia





T = TypeVar("T", bound="GetExpediaReservationAccessInstructionsResponse202")



@_attrs_define
class GetExpediaReservationAccessInstructionsResponse202:
    """ 
        Attributes:
            status (GetExpediaReservationAccessInstructionsResponse202Status | Unset):
            job_id (str | Unset):
            poll (str | Unset):
            expedia (GetExpediaReservationAccessInstructionsResponse202Expedia | Unset): The Expedia property and room type
                the listing is a unit of.
            message (str | Unset):
     """

    status: GetExpediaReservationAccessInstructionsResponse202Status | Unset = UNSET
    job_id: str | Unset = UNSET
    poll: str | Unset = UNSET
    expedia: GetExpediaReservationAccessInstructionsResponse202Expedia | Unset = UNSET
    message: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_expedia_reservation_access_instructions_response_202_expedia import GetExpediaReservationAccessInstructionsResponse202Expedia
        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value


        job_id = self.job_id

        poll = self.poll

        expedia: dict[str, Any] | Unset = UNSET
        if not isinstance(self.expedia, Unset):
            expedia = self.expedia.to_dict()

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
        if expedia is not UNSET:
            field_dict["expedia"] = expedia
        if message is not UNSET:
            field_dict["message"] = message

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_expedia_reservation_access_instructions_response_202_expedia import GetExpediaReservationAccessInstructionsResponse202Expedia
        d = dict(src_dict)
        _status = d.pop("status", UNSET)
        status: GetExpediaReservationAccessInstructionsResponse202Status | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = GetExpediaReservationAccessInstructionsResponse202Status(_status)




        job_id = d.pop("jobId", UNSET)

        poll = d.pop("poll", UNSET)

        _expedia = d.pop("expedia", UNSET)
        expedia: GetExpediaReservationAccessInstructionsResponse202Expedia | Unset
        if isinstance(_expedia,  Unset):
            expedia = UNSET
        else:
            expedia = GetExpediaReservationAccessInstructionsResponse202Expedia.from_dict(_expedia)




        message = d.pop("message", UNSET)

        get_expedia_reservation_access_instructions_response_202 = cls(
            status=status,
            job_id=job_id,
            poll=poll,
            expedia=expedia,
            message=message,
        )


        get_expedia_reservation_access_instructions_response_202.additional_properties = d
        return get_expedia_reservation_access_instructions_response_202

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
