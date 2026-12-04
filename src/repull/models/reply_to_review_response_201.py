from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ReplyToReviewResponse201")



@_attrs_define
class ReplyToReviewResponse201:
    """ 
        Attributes:
            id (str | Unset):
            platform (str | Unset):
            pms (None | str | Unset): The PMS the reply went through, when the review came from one.
            response (str | Unset):
            job_id (None | str | Unset): Expedia: the Partner Central job posting the reply.
            status (str | Unset): Expedia: `queued` — the reply is being posted through Partner Central.
     """

    id: str | Unset = UNSET
    platform: str | Unset = UNSET
    pms: None | str | Unset = UNSET
    response: str | Unset = UNSET
    job_id: None | str | Unset = UNSET
    status: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        platform = self.platform

        pms: None | str | Unset
        if isinstance(self.pms, Unset):
            pms = UNSET
        else:
            pms = self.pms

        response = self.response

        job_id: None | str | Unset
        if isinstance(self.job_id, Unset):
            job_id = UNSET
        else:
            job_id = self.job_id

        status = self.status


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if platform is not UNSET:
            field_dict["platform"] = platform
        if pms is not UNSET:
            field_dict["pms"] = pms
        if response is not UNSET:
            field_dict["response"] = response
        if job_id is not UNSET:
            field_dict["jobId"] = job_id
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        platform = d.pop("platform", UNSET)

        def _parse_pms(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pms = _parse_pms(d.pop("pms", UNSET))


        response = d.pop("response", UNSET)

        def _parse_job_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        job_id = _parse_job_id(d.pop("jobId", UNSET))


        status = d.pop("status", UNSET)

        reply_to_review_response_201 = cls(
            id=id,
            platform=platform,
            pms=pms,
            response=response,
            job_id=job_id,
            status=status,
        )


        reply_to_review_response_201.additional_properties = d
        return reply_to_review_response_201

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
