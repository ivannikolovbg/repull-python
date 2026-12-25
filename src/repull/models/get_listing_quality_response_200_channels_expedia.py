from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.get_listing_quality_response_200_channels_expedia_status import GetListingQualityResponse200ChannelsExpediaStatus
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.get_listing_quality_response_200_channels_expedia_data import GetListingQualityResponse200ChannelsExpediaData
  from ..models.get_listing_quality_response_200_channels_expedia_error import GetListingQualityResponse200ChannelsExpediaError
  from ..models.get_listing_quality_response_200_channels_expedia_expedia import GetListingQualityResponse200ChannelsExpediaExpedia





T = TypeVar("T", bound="GetListingQualityResponse200ChannelsExpedia")



@_attrs_define
class GetListingQualityResponse200ChannelsExpedia:
    """ Expedia: the answer of `GET /v1/channels/expedia/listings/{id}/quality` — Partner Central's content score, next
    steps and subscores.

        Attributes:
            status (GetListingQualityResponse200ChannelsExpediaStatus): `ok`: the rest of the entry is the channel's answer.
                `pending`: the channel's read is still running (`jobId`, `poll`). `unavailable`: the channel could not be read;
                `error` says why.
            data (GetListingQualityResponse200ChannelsExpediaData | Unset):
            expedia (GetListingQualityResponse200ChannelsExpediaExpedia | Unset):
            job_id (str | Unset):
            poll (str | Unset): `pending` only: where to read the outcome.
            http_status (int | Unset): `unavailable` only: the status the channel's own route answered with. Example: 422.
            error (GetListingQualityResponse200ChannelsExpediaError | Unset): `unavailable` only: the channel route's error,
                verbatim.
     """

    status: GetListingQualityResponse200ChannelsExpediaStatus
    data: GetListingQualityResponse200ChannelsExpediaData | Unset = UNSET
    expedia: GetListingQualityResponse200ChannelsExpediaExpedia | Unset = UNSET
    job_id: str | Unset = UNSET
    poll: str | Unset = UNSET
    http_status: int | Unset = UNSET
    error: GetListingQualityResponse200ChannelsExpediaError | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_listing_quality_response_200_channels_expedia_data import GetListingQualityResponse200ChannelsExpediaData
        from ..models.get_listing_quality_response_200_channels_expedia_error import GetListingQualityResponse200ChannelsExpediaError
        from ..models.get_listing_quality_response_200_channels_expedia_expedia import GetListingQualityResponse200ChannelsExpediaExpedia
        status = self.status.value

        data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.data, Unset):
            data = self.data.to_dict()

        expedia: dict[str, Any] | Unset = UNSET
        if not isinstance(self.expedia, Unset):
            expedia = self.expedia.to_dict()

        job_id = self.job_id

        poll = self.poll

        http_status = self.http_status

        error: dict[str, Any] | Unset = UNSET
        if not isinstance(self.error, Unset):
            error = self.error.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "status": status,
        })
        if data is not UNSET:
            field_dict["data"] = data
        if expedia is not UNSET:
            field_dict["expedia"] = expedia
        if job_id is not UNSET:
            field_dict["jobId"] = job_id
        if poll is not UNSET:
            field_dict["poll"] = poll
        if http_status is not UNSET:
            field_dict["httpStatus"] = http_status
        if error is not UNSET:
            field_dict["error"] = error

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_listing_quality_response_200_channels_expedia_data import GetListingQualityResponse200ChannelsExpediaData
        from ..models.get_listing_quality_response_200_channels_expedia_error import GetListingQualityResponse200ChannelsExpediaError
        from ..models.get_listing_quality_response_200_channels_expedia_expedia import GetListingQualityResponse200ChannelsExpediaExpedia
        d = dict(src_dict)
        status = GetListingQualityResponse200ChannelsExpediaStatus(d.pop("status"))




        _data = d.pop("data", UNSET)
        data: GetListingQualityResponse200ChannelsExpediaData | Unset
        if isinstance(_data,  Unset):
            data = UNSET
        else:
            data = GetListingQualityResponse200ChannelsExpediaData.from_dict(_data)




        _expedia = d.pop("expedia", UNSET)
        expedia: GetListingQualityResponse200ChannelsExpediaExpedia | Unset
        if isinstance(_expedia,  Unset):
            expedia = UNSET
        else:
            expedia = GetListingQualityResponse200ChannelsExpediaExpedia.from_dict(_expedia)




        job_id = d.pop("jobId", UNSET)

        poll = d.pop("poll", UNSET)

        http_status = d.pop("httpStatus", UNSET)

        _error = d.pop("error", UNSET)
        error: GetListingQualityResponse200ChannelsExpediaError | Unset
        if isinstance(_error,  Unset):
            error = UNSET
        else:
            error = GetListingQualityResponse200ChannelsExpediaError.from_dict(_error)




        get_listing_quality_response_200_channels_expedia = cls(
            status=status,
            data=data,
            expedia=expedia,
            job_id=job_id,
            poll=poll,
            http_status=http_status,
            error=error,
        )


        get_listing_quality_response_200_channels_expedia.additional_properties = d
        return get_listing_quality_response_200_channels_expedia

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
