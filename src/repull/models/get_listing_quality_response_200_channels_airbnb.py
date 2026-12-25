from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.get_listing_quality_response_200_channels_airbnb_status import GetListingQualityResponse200ChannelsAirbnbStatus
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.airbnb_data_freshness import AirbnbDataFreshness
  from ..models.get_listing_quality_response_200_channels_airbnb_error import GetListingQualityResponse200ChannelsAirbnbError
  from ..models.get_listing_quality_response_200_channels_airbnb_host_type_0 import GetListingQualityResponse200ChannelsAirbnbHostType0





T = TypeVar("T", bound="GetListingQualityResponse200ChannelsAirbnb")



@_attrs_define
class GetListingQualityResponse200ChannelsAirbnb:
    """ Airbnb: the answer of `GET /v1/channels/airbnb/listings/{id}/quality` (quality standards, reservation issues and
    monthly quality stats, from Repull's copy). With `type=stats|all` it carries `host`, the host account's monthly
    quality stats (`source` says whether they are Airbnb's own numbers or summed from the host's listings in your
    workspace).

        Attributes:
            status (GetListingQualityResponse200ChannelsAirbnbStatus): `ok`: the rest of the entry is the channel's answer.
                `pending`: the channel's read is still running (`jobId`, `poll`). `unavailable`: the channel could not be read;
                `error` says why.
            data (Any | Unset): Shape depends on `type`, as on the Airbnb route.
            host (GetListingQualityResponse200ChannelsAirbnbHostType0 | None | Unset): Quality statistics for the Airbnb
                HOST ACCOUNT the listing is connected through, month by month, newest first. Returned with `type=stats` and
                `type=all`. `source` says where the months come from: `airbnb` = Airbnb's own numbers for the host account (used
                whenever Repull has them); `listings_aggregate` = summed by Repull from the stats of that host's listings in
                your workspace that your API key can read (inactive listings and listings in other workspaces are left out).
                Airbnb's quality statistics API currently returns listing rows only, so `listings_aggregate` is what you get
                today: the two counts are summed, the two rates are `null`, and `listingsCovered` gives the basis of each month.
                `monthly` is empty when no month is stored yet; `host` is `null` when the listing's Airbnb connection has no
                host account.
            data_freshness (AirbnbDataFreshness | Unset): Top-level freshness indicator for any DB-backed Airbnb read. Tells
                consumers WHY a column may be `null` or stale without sprinkling per-row error envelopes through the response.
                The endpoint always returns 200 + DB data; this field is the single signal for "should I prompt the user to
                reconnect / wait for sync?".

                A workspace can connect several Airbnb accounts, so the answer has two levels. `accounts[]` carries the verdict
                per account; the top-level fields aggregate it. Scope a request with `?account_id=` and `accounts[]` holds
                exactly that account, with the top-level fields mirroring it.
            http_status (int | Unset): `unavailable` only: the status the channel's own route answered with. Example: 422.
            error (GetListingQualityResponse200ChannelsAirbnbError | Unset): `unavailable` only: the channel route's error,
                verbatim.
     """

    status: GetListingQualityResponse200ChannelsAirbnbStatus
    data: Any | Unset = UNSET
    host: GetListingQualityResponse200ChannelsAirbnbHostType0 | None | Unset = UNSET
    data_freshness: AirbnbDataFreshness | Unset = UNSET
    http_status: int | Unset = UNSET
    error: GetListingQualityResponse200ChannelsAirbnbError | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.airbnb_data_freshness import AirbnbDataFreshness
        from ..models.get_listing_quality_response_200_channels_airbnb_error import GetListingQualityResponse200ChannelsAirbnbError
        from ..models.get_listing_quality_response_200_channels_airbnb_host_type_0 import GetListingQualityResponse200ChannelsAirbnbHostType0
        status = self.status.value

        data = self.data

        host: dict[str, Any] | None | Unset
        if isinstance(self.host, Unset):
            host = UNSET
        elif isinstance(self.host, GetListingQualityResponse200ChannelsAirbnbHostType0):
            host = self.host.to_dict()
        else:
            host = self.host

        data_freshness: dict[str, Any] | Unset = UNSET
        if not isinstance(self.data_freshness, Unset):
            data_freshness = self.data_freshness.to_dict()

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
        if host is not UNSET:
            field_dict["host"] = host
        if data_freshness is not UNSET:
            field_dict["dataFreshness"] = data_freshness
        if http_status is not UNSET:
            field_dict["httpStatus"] = http_status
        if error is not UNSET:
            field_dict["error"] = error

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.airbnb_data_freshness import AirbnbDataFreshness
        from ..models.get_listing_quality_response_200_channels_airbnb_error import GetListingQualityResponse200ChannelsAirbnbError
        from ..models.get_listing_quality_response_200_channels_airbnb_host_type_0 import GetListingQualityResponse200ChannelsAirbnbHostType0
        d = dict(src_dict)
        status = GetListingQualityResponse200ChannelsAirbnbStatus(d.pop("status"))




        data = d.pop("data", UNSET)

        def _parse_host(data: object) -> GetListingQualityResponse200ChannelsAirbnbHostType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                host_type_0 = GetListingQualityResponse200ChannelsAirbnbHostType0.from_dict(data)



                return host_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetListingQualityResponse200ChannelsAirbnbHostType0 | None | Unset, data)

        host = _parse_host(d.pop("host", UNSET))


        _data_freshness = d.pop("dataFreshness", UNSET)
        data_freshness: AirbnbDataFreshness | Unset
        if isinstance(_data_freshness,  Unset):
            data_freshness = UNSET
        else:
            data_freshness = AirbnbDataFreshness.from_dict(_data_freshness)




        http_status = d.pop("httpStatus", UNSET)

        _error = d.pop("error", UNSET)
        error: GetListingQualityResponse200ChannelsAirbnbError | Unset
        if isinstance(_error,  Unset):
            error = UNSET
        else:
            error = GetListingQualityResponse200ChannelsAirbnbError.from_dict(_error)




        get_listing_quality_response_200_channels_airbnb = cls(
            status=status,
            data=data,
            host=host,
            data_freshness=data_freshness,
            http_status=http_status,
            error=error,
        )


        get_listing_quality_response_200_channels_airbnb.additional_properties = d
        return get_listing_quality_response_200_channels_airbnb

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
