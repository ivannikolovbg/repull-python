from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.expedia_job_status import ExpediaJobStatus
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.expedia_job_result import ExpediaJobResult





T = TypeVar("T", bound="ExpediaJob")



@_attrs_define
class ExpediaJob:
    """ 
        Attributes:
            job_id (str):
            status (ExpediaJobStatus):
            op (str | Unset): What the job does, e.g. `create_property`, `update_content`, `save_room_type`, `add_photos`,
                `get_property`.
            result (ExpediaJobResult | Unset): On success. `create_property`: `{ propertyId, roomTypes:[{roomTypeId,
                roomTypeKey, units}], published }`. `save_room_type`: `{ roomTypeId, roomTypeKey }`.
            error (str | Unset): On failure: what Partner Central refused or why the job stopped.
     """

    job_id: str
    status: ExpediaJobStatus
    op: str | Unset = UNSET
    result: ExpediaJobResult | Unset = UNSET
    error: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.expedia_job_result import ExpediaJobResult
        job_id = self.job_id

        status = self.status.value

        op = self.op

        result: dict[str, Any] | Unset = UNSET
        if not isinstance(self.result, Unset):
            result = self.result.to_dict()

        error = self.error


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "jobId": job_id,
            "status": status,
        })
        if op is not UNSET:
            field_dict["op"] = op
        if result is not UNSET:
            field_dict["result"] = result
        if error is not UNSET:
            field_dict["error"] = error

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.expedia_job_result import ExpediaJobResult
        d = dict(src_dict)
        job_id = d.pop("jobId")

        status = ExpediaJobStatus(d.pop("status"))




        op = d.pop("op", UNSET)

        _result = d.pop("result", UNSET)
        result: ExpediaJobResult | Unset
        if isinstance(_result,  Unset):
            result = UNSET
        else:
            result = ExpediaJobResult.from_dict(_result)




        error = d.pop("error", UNSET)

        expedia_job = cls(
            job_id=job_id,
            status=status,
            op=op,
            result=result,
            error=error,
        )


        expedia_job.additional_properties = d
        return expedia_job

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
