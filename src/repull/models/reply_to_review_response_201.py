from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.reply_to_review_response_201_reply_status_type_1 import ReplyToReviewResponse201ReplyStatusType1
from ..models.reply_to_review_response_201_reply_status_type_2_type_1 import ReplyToReviewResponse201ReplyStatusType2Type1
from ..models.reply_to_review_response_201_reply_status_type_3_type_1 import ReplyToReviewResponse201ReplyStatusType3Type1
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime






T = TypeVar("T", bound="ReplyToReviewResponse201")



@_attrs_define
class ReplyToReviewResponse201:
    """ 
        Attributes:
            id (str | Unset):
            platform (str | Unset):
            pms (None | str | Unset): The PMS the reply went through, when the review came from one.
            response (str | Unset): The reply. Booking.com: as Booking.com holds it after the read-back.
            reply_status (None | ReplyToReviewResponse201ReplyStatusType1 | ReplyToReviewResponse201ReplyStatusType2Type1 |
                ReplyToReviewResponse201ReplyStatusType3Type1 | Unset): Booking.com: where the reply stands in Booking.com's
                moderation — `pending` right after sending (Booking.com approves replies before guests see them), `published`
                once approved. Same field as on `GET /v1/reviews/{id}`, which keeps it current.
            reply_status_at (datetime.datetime | None | Unset): Booking.com: when Booking.com recorded `replyStatus`
                (approval time for `published`, send time for `pending`).
            edited (bool | Unset): Booking.com: `true` when the reply replaced one Booking.com had rejected (sent as an edit
                through the Extranet login).
            job_id (None | str | Unset): Expedia: the Partner Central job posting the reply.
            status (str | Unset): Expedia: `queued` — the reply is being posted through Partner Central.
     """

    id: str | Unset = UNSET
    platform: str | Unset = UNSET
    pms: None | str | Unset = UNSET
    response: str | Unset = UNSET
    reply_status: None | ReplyToReviewResponse201ReplyStatusType1 | ReplyToReviewResponse201ReplyStatusType2Type1 | ReplyToReviewResponse201ReplyStatusType3Type1 | Unset = UNSET
    reply_status_at: datetime.datetime | None | Unset = UNSET
    edited: bool | Unset = UNSET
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

        reply_status: None | str | Unset
        if isinstance(self.reply_status, Unset):
            reply_status = UNSET
        elif isinstance(self.reply_status, ReplyToReviewResponse201ReplyStatusType1):
            reply_status = self.reply_status.value
        elif isinstance(self.reply_status, ReplyToReviewResponse201ReplyStatusType2Type1):
            reply_status = self.reply_status.value
        elif isinstance(self.reply_status, ReplyToReviewResponse201ReplyStatusType3Type1):
            reply_status = self.reply_status.value
        else:
            reply_status = self.reply_status

        reply_status_at: None | str | Unset
        if isinstance(self.reply_status_at, Unset):
            reply_status_at = UNSET
        elif isinstance(self.reply_status_at, datetime.datetime):
            reply_status_at = self.reply_status_at.isoformat()
        else:
            reply_status_at = self.reply_status_at

        edited = self.edited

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
        if reply_status is not UNSET:
            field_dict["replyStatus"] = reply_status
        if reply_status_at is not UNSET:
            field_dict["replyStatusAt"] = reply_status_at
        if edited is not UNSET:
            field_dict["edited"] = edited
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

        def _parse_reply_status(data: object) -> None | ReplyToReviewResponse201ReplyStatusType1 | ReplyToReviewResponse201ReplyStatusType2Type1 | ReplyToReviewResponse201ReplyStatusType3Type1 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                reply_status_type_1 = ReplyToReviewResponse201ReplyStatusType1(data)



                return reply_status_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                reply_status_type_2_type_1 = ReplyToReviewResponse201ReplyStatusType2Type1(data)



                return reply_status_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                reply_status_type_3_type_1 = ReplyToReviewResponse201ReplyStatusType3Type1(data)



                return reply_status_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReplyToReviewResponse201ReplyStatusType1 | ReplyToReviewResponse201ReplyStatusType2Type1 | ReplyToReviewResponse201ReplyStatusType3Type1 | Unset, data)

        reply_status = _parse_reply_status(d.pop("replyStatus", UNSET))


        def _parse_reply_status_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                reply_status_at_type_0 = isoparse(data)



                return reply_status_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        reply_status_at = _parse_reply_status_at(d.pop("replyStatusAt", UNSET))


        edited = d.pop("edited", UNSET)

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
            reply_status=reply_status,
            reply_status_at=reply_status_at,
            edited=edited,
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
